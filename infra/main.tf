terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
  subscription_id = "0127930b-70b5-42cd-baf2-a12bd61ecd91"
}

# --- Resource group ---
resource "azurerm_resource_group" "rag" {
  name     = "rag-rg"
  location = "swedencentral"
}

# --- Container registry ---
resource "azurerm_container_registry" "acr" {
  name                = "ragacrst4471"
  resource_group_name = azurerm_resource_group.rag.name
  location            = azurerm_resource_group.rag.location
  sku                 = "Basic"
  admin_enabled       = true
}

# --- Container Apps environment ---
resource "azurerm_container_app_environment" "env" {
  name                = "rag-env"
  resource_group_name = azurerm_resource_group.rag.name
  location            = azurerm_resource_group.rag.location
}

# --- Container app (created by Terraform with a placeholder; pipeline deploys real images) ---
resource "azurerm_container_app" "app" {
  name                         = "rag-app"
  container_app_environment_id = azurerm_container_app_environment.env.id
  resource_group_name          = azurerm_resource_group.rag.name
  revision_mode                = "Single"

  secret {
    name  = "acr-password"
    value = azurerm_container_registry.acr.admin_password
  }

  registry {
    server               = azurerm_container_registry.acr.login_server
    username             = azurerm_container_registry.acr.admin_username
    password_secret_name = "acr-password"
  }

  template {
    min_replicas = 1
    max_replicas = 10
    container {
      name   = "rag-app"
      image  = "mcr.microsoft.com/k8se/quickstart:latest"
      cpu    = 0.25
      memory = "0.5Gi"
    }
  }

  ingress {
    external_enabled = true
    target_port      = 8000
    traffic_weight {
      latest_revision = true
      percentage      = 100
    }
  }

  lifecycle {
    ignore_changes = [
      template[0].container[0].image,
      template[0].container[0].env,
      secret,
    ]
  }
}



# --- OIDC role assignment (Contributor on the resource group) ---
resource "azurerm_role_assignment" "github_oidc" {
  scope                = azurerm_resource_group.rag.id
  role_definition_name = "Contributor"
  principal_id         = "f87ec97b-2582-4357-baa3-c29139d561ec"
}