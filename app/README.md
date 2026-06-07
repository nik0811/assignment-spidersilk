# CSV Processor Application

A web application for uploading and processing CSV files with S3 storage.

## Structure

```
├── app/                    # FastAPI application
│   ├── src/
│   │   ├── main.py        # Application code
│   │   ├── templates/     # HTML templates
│   │   └── static/        # CSS files
│   ├── nginx/             # Nginx config and Dockerfile
│   ├── Dockerfile
│   └── requirements.txt
├── helm/                   # Helm chart
│   └── csv-processor/
│       ├── templates/     # K8s manifests
│       ├── values.yaml    # Default values
│       ├── values-dev.yaml
│       └── values-prod.yaml
├── ansible/               # Configuration management
│   ├── playbook.yml
│   ├── inventory.ini
│   ├── group_vars/
│   └── roles/
└── terraform/             # S3 infrastructure
    ├── main.tf
    ├── s3.tf
    ├── variables.tf
    └── outputs.tf
```

## Quick Start

### Build Docker Images

```bash
cd app
docker build -t csv-processor .
docker build -t csv-processor-nginx -f nginx/Dockerfile .
```

### Deploy S3 Bucket

```bash
cd terraform
terraform init
terraform apply
```

### Deploy to Kubernetes

Using Helm:
```bash
helm install csv-processor helm/csv-processor -f helm/csv-processor/values-dev.yaml
```

Using Ansible:
```bash
cd ansible
ansible-playbook -i inventory.ini playbook.yml -e "env=dev"
```

## Features

- Upload CSV files (ID, Name, Price format)
- View parsed data
- Automatic S3 upload
- List processed files
- Auto-scaling with HPA
- Glacier transition after 30 days
