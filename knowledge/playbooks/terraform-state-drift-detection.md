title: Detect and fix Terraform state drift
keywords: terraform state drift detection, manuel degisiklik senkronizasyon, plan kontrolu
1. Avoid making manual changes to infrastructure managed by Terraform.
2. Run terraform plan regularly to detect drift between state and actual infrastructure.
3. Investigate any detected drift to understand what caused it.
4. Reconcile drift by either updating the configuration or importing the manual change properly.
Pitfalls: making manual changes outside Terraform without reconciling them can cause a later terraform apply to unexpectedly revert or conflict with that manual change.
