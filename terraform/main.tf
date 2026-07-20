resource "yandex_iam_service_account" "backup_bot_sa" {
  name        = "${var.vm_name}-sa"
  description = "Service account for DB backup bot"
}

resource "yandex_resourcemanager_folder_iam_member" "backup_bot_sa_editor" {
  folder_id   = var.folder_id
  role        = "editor"
  member      = "serviceAccount:${yandex_iam_service_account.backup_bot_sa.id}"
}

resource "yandex_vpc_address" "backup_bot_ip" {
  name = "${var.vm_name}-address"
  
  external_ipv4_address {
    zone_id = var.zone
  }
}

resource "yandex_vpc_network" "default" {
  name = "${var.vm_name}-network"
}

resource "yandex_vpc_subnet" "default" {
  name           = "${var.vm_name}-subnet"
  zone           = var.zone
  network_id     = yandex_vpc_network.default.id
  v4_cidr_blocks = ["10.0.1.0/24"]
}

resource "yandex_vpc_security_group" "backup_bot_sg" {
  name        = "${var.vm_name}-security-group"
  description = "Security group for DB backup bot"
  network_id  = yandex_vpc_network.default.id
  
  ingress {
    protocol       = "TCP"
    description    = "SSH access"
    port           = 22
    v4_cidr_blocks = ["0.0.0.0/0"]
  }
  
  egress {
    protocol       = "TCP"
    description    = "Outbound HTTPS"
    port           = 443
    v4_cidr_blocks = ["0.0.0.0/0"]
  }
  
  egress {
    protocol       = "TCP"
    description    = "Outbound HTTP"
    port           = 80
    v4_cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "yandex_compute_instance" "backup_bot_vm" {
  name        = var.vm_name
  platform_id = "standard-v3"
  
  resources {
    cores  = var.vm_cores
    memory = var.vm_memory
  }
  
  boot_disk {
    initialize_params {
      image_id = data.yandex_compute_image.ubuntu_2204.image_id
      type     = "network-ssd"
      size     = var.disk_size
    }
  }
  
  network_interface {
    subnet_id          = yandex_vpc_subnet.default.id
    nat                = true
    nat_ip_address     = yandex_vpc_address.backup_bot_ip.external_ipv4_address[0].address
    security_group_ids = [yandex_vpc_security_group.backup_bot_sg.id]
  }
  
  metadata = {
    ssh-keys  = "ubuntu:${file("~/.ssh/id_rsa.pub")}"
    user-data = templatefile("${path.module}/cloud-init.sh", {
      telegram_bot_token = var.telegram_bot_token
      telegram_chat_id   = var.telegram_chat_id
      db_host           = var.db_host
      db_port           = var.db_port
      db_name           = var.db_name
      db_user           = var.db_user
      db_password       = var.db_password
      backup_cron       = var.backup_cron
    })
  }
  
  service_account_id = yandex_iam_service_account.backup_bot_sa.id
}

data "yandex_compute_image" "ubuntu_2204" {
  family = "ubuntu-2204-lts"
}