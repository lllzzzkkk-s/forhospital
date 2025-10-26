#!/usr/bin/env python3
import datetime


def main():
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[sample_script] Python 脚本已执行，当前时间：{timestamp}")


if __name__ == "__main__":
    main()
