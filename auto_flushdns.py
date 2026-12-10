import os
import sys
import time
import ctypes
import subprocess

# 改成你电脑上 flushdns.bat 的真实路径
bat_path = r"C:\Users\DELL\Desktop\手机文件\flushdns.bat"

# 每隔多少秒执行一次，60 秒 = 1 分钟
interval = 60


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False


def run_flushdns():
    if not os.path.exists(bat_path):
        print(f"找不到文件：{bat_path}")
        print("请检查路径是否正确")
        return

    result = subprocess.run(
        [bat_path],
        shell=True,
        check=False
    )

    print(f"已执行：{time.strftime('%Y-%m-%d %H:%M:%S')}，返回码：{result.returncode}")


def main():
    print("程序启动中...")

    while True:
        run_flushdns()
        time.sleep(interval)


if __name__ == "__main__":
    if not is_admin():
        print("当前不是管理员权限，正在尝试以管理员身份重新启动...")

        params = f'"{os.path.abspath(sys.argv[0])}"'

        try:
            ctypes.windll.shell32.ShellExecuteW(
                None,
                "runas",
                sys.executable,
                params,
                None,
                1
            )
        except Exception as e:
            print("提权失败：", e)

        sys.exit()

    main()