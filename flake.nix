{
  description = "ambiente python com pip e instalação automática de dependências.";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  inputs.flake-utils.url = "github:numtide/flake-utils";

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        python = pkgs.python3.withPackages (ps: with ps; [ pip virtualenv ]);
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = [ python ];
          shellHook = ''
            if [ ! -d ".venv" ]; then
              python -m venv .venv
            fi
            source .venv/bin/activate
            pip install -r requirements.txt
          '';
        };
      }
    );
}
