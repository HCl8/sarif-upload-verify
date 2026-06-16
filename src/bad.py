import subprocess


def run_user_code(payload: str):
    # 故意的安全问题，用于验证扫描器上传链路
    return eval(payload)  # noqa


def run_cmd(cmd: str):
    return subprocess.run(cmd, shell=True)  # noqa
