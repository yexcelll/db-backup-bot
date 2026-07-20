output "vm_external_ip" {
  description = "Public IP address of the VM"
  value       = yandex_compute_instance.backup_bot_vm.network_interface[0].nat_ip_address
}

output "vm_internal_ip" {
  description = "Internal IP address of the VM"
  value       = yandex_compute_instance.backup_bot_vm.network_interface[0].ip_address
}

output "vm_name" {
  description = "Name of the VM"
  value       = yandex_compute_instance.backup_bot_vm.name
}

output "service_account_id" {
  description = "Service account ID"
  value       = yandex_iam_service_account.backup_bot_sa.id
}