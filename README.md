# DevOps Case Study - CSV Processor

## Architecture

![Architecture Diagram](static/diagram.png)

## Structure

```
├── app/          # FastAPI web application
├── helm/         # Helm chart
├── ansible/      # Configuration management
├── terraform/    # S3 bucket with Glacier
└── infra/        # Kops cluster config
```

## K8s Cluster (kops)

Configs at `infra/kops/test/`. Has mixed instance groups with spot and on-demand nodes, cluster autoscaler enabled.

| Instance Group | Lifecycle | Type | Min-Max |
|----------------|-----------|------|---------|
| spidersilk-ondemand | On-Demand | t3.small | 1-3 |
| spidersilk-spot | Spot | t3.small | 0-5 |
| control-plane (x3) | On-Demand | t3.medium | 1 |

## Infra

- **Deployment** - Nginx + FastAPI in same pod, sharing static files via `emptyDir` volume
- **Service** - LoadBalancer to expose the app
- **HPA** - Auto-scales pods (2-10) on CPU
- **Ansible** - App configs managed through roles and group vars
- **Helm** - Reusable chart with per-environment values (dev/prod)

## Web Application

Python (FastAPI) app that:
- Lets you upload a CSV file
- Parses and prints content to browser
- Shows previously processed files
- Uploads processed CSV to S3

## S3 Glacier

Terraform creates the S3 bucket with a lifecycle rule that moves files to Glacier after 30 days.

## How to Run

```bash
# Build images
cd app
docker build -t csv-processor .
docker build -t csv-processor-nginx -f nginx/Dockerfile .

# Deploy
helm install csv-processor helm/csv-processor -n csv-processor

# Ansible
cd ansible
ansible-playbook -i inventory.ini playbook.yml -e "env=dev"

# Terraform (S3)
cd terraform
terraform init && terraform apply
```
