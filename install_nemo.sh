#!/bin/bash

# Clone NeMo repository
git clone https://github.com/AI4Bharat/NeMo.git
cd NeMo

# Checkout to the specific branch
git checkout nemo-v2

# Convert script to Unix format if needed
dos2unix reinstall.sh

# Install NeMo
bash reinstall.sh
