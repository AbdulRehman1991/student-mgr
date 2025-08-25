#!/bin/bash
set -e
echo "[install] Ensuring Docker is installed..."
if ! command -v docker &>/dev/null; then
  yum update -y
  yum install -y docker
  systemctl enable docker
  systemctl start docker
fi