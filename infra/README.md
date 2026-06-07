# Infrastructure

Kops cluster setup for test environment.

## Cluster

- **Name:** test-spidersilk.k8s.local
- **Kubernetes:** 1.32.0
- **Region:** us-east-1 (3 AZs)
- **State Store:** s3://spidersilk-kops-state

## Setup

```bash
# Create state store (once)
aws s3 mb s3://spidersilk-kops-state --region us-east-1

# Create cluster
export KOPS_STATE_STORE=s3://spidersilk-kops-state
kops create -f infra/kops/test/cluster.yml
kops create -f infra/kops/test/ig.yml
kops update cluster test-spidersilk.k8s.local --yes
kops validate cluster test-spidersilk.k8s.local --wait 15m
```

## Addons

```bash
kubectl apply -k infra/kops/test/addons/
```

## Delete

```bash
kops delete cluster test-spidersilk.k8s.local --yes
```
