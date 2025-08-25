#!/bin/bash
APP_NAME="student-mgr"
if [ $(docker ps -q -f name=$APP_NAME) ]; then
  echo "[stop_old] Stopping container..."
  docker stop $APP_NAME
  docker rm $APP_NAME
fi