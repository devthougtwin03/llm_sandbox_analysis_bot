
from llm_sandbox import SandboxSession

SANDBOX_RUNTIME = {
    "network_mode": "none",
    "mem_limit": "1g",
    "pids_limit": 128,
    "cap_drop": ["ALL"],
    "cap_add": ["DAC_OVERRIDE"],
    "security_opt": ["no-new-privileges:true"],
}


class CodeSandbox:

    def __init__(self):
        self.session = None

    def __enter__(self):
        self.session = SandboxSession(
            lang="python",
            image="csv-analysis-sandbox",
            keep_template=True,
            runtime_configs=SANDBOX_RUNTIME,
            verbose=False
        )
        self.session.__enter__()
        return self

    def execute(self, code: str):

        try:
            result = self.session.run(
                code,
                timeout=30
            )

            return {
                "status": "success" if result.exit_code == 0 else "error",
                "exit_code": result.exit_code,
                "output": result.stdout,
                "error": result.stderr
            }

        except Exception as e:
            return {
                "status": "error",
                "exit_code": None,
                "output": "",
                "error": str(e)
            }
    
    def upload_file(self, host_path, container_path):
        self.session.copy_to_runtime(host_path, container_path)

    def download_file(self, container_path, host_path):
        self.session.copy_from_runtime(container_path, host_path)


    def __exit__(self, exc_type, exc_val, exc_tb):
        return self.session.__exit__(
            exc_type, exc_val, exc_tb
        )
