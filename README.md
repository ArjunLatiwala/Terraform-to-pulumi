# Terraform → Pulumi Migration

> **Project**: `terraform-to-pulumi`
> **Objective**: Migrate Terraform-managed AWS infrastructure to Pulumi
> **Result**: Pulumi is now the single source of truth for infrastructure management.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Terraform Setup & Initial Run](#terraform-setup--initial-run)
3. [Pulumi Conversion](#pulumi-conversion)
4. [Pulumi Stack & Resource Import](#pulumi-stack--resource-import)
5. [Pulumi Preview & Apply](#pulumi-preview--apply)
6. [Terraform State Cleanup](#terraform-state-cleanup)
7. [Key Learnings & Best Practices](#key-learnings--best-practices)
8. [Command Reference](#command-reference)
9. [Workflow Summary](#workflow-summary)

---

## Prerequisites

### Install Terraform

```bash
sudo snap install terraform --classic
terraform version
```

### Install Pulumi

```bash
curl -fsSL https://get.pulumi.com | sh
pulumi version
```

### Configure AWS Credentials

```bash
export AWS_ACCESS_KEY_ID="YOUR_KEY"
export AWS_SECRET_ACCESS_KEY="YOUR_SECRET"
export AWS_DEFAULT_REGION="us-east-1"
```

---

## Terraform Setup & Initial Run

### Prepare Terraform Files

Ensure the following files are present and valid:

- `main.tf`
- `variables.tf`
- `outputs.tf`

> **Note:** Fix any syntax issues before proceeding (e.g. `utput → output`, `cription → description`).

### Initialize Terraform

```bash
terraform init
```

### Apply Infrastructure

```bash
terraform apply
```

This creates:

- **EC2 Instance**: `aws_instance.web_server`
- **Security Group**: `aws_security_group.web_sg`

### Verify Resources

```bash
terraform state list
terraform state show aws_instance.web_server
terraform state show aws_security_group.web_sg
```

---

## Pulumi Conversion

### Convert Terraform to Pulumi

```bash
pulumi convert --from terraform --language python
```

This generates:

- `__main__.py`
- `Pulumi.yaml`
- `requirements.txt`

### Fix Generated Code

The auto-generated code may need manual adjustments. At minimum, define missing variables:

```python
ami = "ami-0c02fb55956c7d316"
instance_type = "t2.micro"
```

Also review and fix:

- Security Group ingress/egress rules
- Output definitions
- Resource tags

---

## Pulumi Stack & Resource Import

### Create Pulumi Stack

```bash
pulumi stack init dev
```

### Import Existing AWS Resources

```bash
pulumi import aws:ec2/securityGroup:SecurityGroup web_sg sg-0ab12c345de678f90
pulumi import aws:ec2/instance:Instance web_server i-0a123456789abcdef
```

> ⚠️ **Important:** Always import resources **before** running `pulumi up` to avoid creating duplicate resources in AWS.

---

## Pulumi Preview & Apply

### Preview Planned Changes

```bash
pulumi preview
```

### Apply Changes

```bash
pulumi up
```

### Export Outputs

```python
pulumi.export("instancePublicIp", web_server.public_ip)
pulumi.export("instanceId", web_server.id)
pulumi.export("securityGroupId", web_sg.id)
```

---

## Terraform State Cleanup

### Remove Migrated Resources from Terraform State

```bash
terraform state rm aws_instance.web_server
terraform state rm aws_security_group.web_sg
```

### Verify

```bash
terraform state list
pulumi stack export | grep "web_server"
```

> **Note:** Removing resources from Terraform state is safe — it does not affect the actual AWS resources. Pulumi now manages them.

---

## Key Learnings & Best Practices

- ✅ Pulumi can fully manage existing Terraform resources after import.
- 🚫 Never run `terraform destroy` on imported resources — use `pulumi destroy` instead.
- 🔧 Auto-generated Pulumi code typically requires manual fixes before it is production-ready.
- 👀 Always run `pulumi preview` before applying changes to catch unexpected diffs.
- 🗂️ Removing Terraform state is safe; the underlying AWS resources remain untouched.
- 🏆 The Pulumi stack is now the single source of truth for these resources.

---

## Command Reference

### Terraform

| Command | Purpose |
|---|---|
| `terraform init` | Initialize project |
| `terraform apply` | Create resources |
| `terraform state list` | List tracked resources |
| `terraform state show <resource>` | Show resource details |
| `terraform state rm <resource>` | Remove resource from state |

### Pulumi

| Command | Purpose |
|---|---|
| `pulumi convert --from terraform --language python` | Convert Terraform to Pulumi |
| `pulumi stack init dev` | Create new stack |
| `pulumi import <TYPE> <NAME> <ID>` | Import existing resource |
| `pulumi preview` | Preview planned changes |
| `pulumi up` | Apply changes |
| `pulumi destroy` | Destroy resources |
| `pulumi stack output` | View stack outputs |

---

## Workflow Summary

```
1.  Terraform setup & init
2.  Apply Terraform resources
3.  Document resource IDs (instance ID, security group ID, etc.)
4.  Run: pulumi convert --from terraform --language python
5.  Fix generated Pulumi code manually
6.  Create Pulumi stack: pulumi stack init dev
7.  Import AWS resources into Pulumi state
8.  Run: pulumi preview → pulumi up
9.  Remove resources from Terraform state
10. Pulumi manages infrastructure completely
```

---

> ✅ **Outcome:** The EC2 instance and Security Group are fully managed by Pulumi. Terraform has been retired for these resources.
