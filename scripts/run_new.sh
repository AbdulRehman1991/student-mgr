#!/bin/bash
set -e
source /opt/codedeploy/student-mgr/image_detail.txt
docker pull $IMAGE
docker run -d --name student-mgr -p 80:8000 $IMAGE