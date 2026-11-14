# Official ZMK development image; contains SDK, west and Python dependencies.
FROM zmkfirmware/zmk-dev-arm:4.1-branch@sha256:77b62cbc6c62ca0026ed9eb511dd7fc2a13692d1b9ddbaf92bca510612390db8
WORKDIR /workspace
COPY init.sh build.sh /opt/vibekbd/
ENTRYPOINT ["/bin/bash"]
