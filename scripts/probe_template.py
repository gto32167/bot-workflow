# -*- coding: utf-8 -*-
"""只读接口探针模板（bot-workflow scripts）。

用途：发版后复测的判包/基线对比/正负向边界用例，统一走本模板扩展。
纪律（见 scripts/README.md）：只读优先；凭据走环境变量；响应完整打印并落盘；
发探针前核对夹具仍在；探针后核零残留。

环境变量：
  PROBE_BASE_URL  接口基址（含完整前缀，如 http://<host>/<gateway>）
  PROBE_TOKEN     访问令牌（不要写死在脚本里）
"""

import json
import os
import sys
import time

import requests

BASE_URL = os.environ.get("PROBE_BASE_URL", "")
TOKEN = os.environ.get("PROBE_TOKEN", "")

if not BASE_URL or not TOKEN:
    print("[配置缺失] 请设置环境变量 PROBE_BASE_URL / PROBE_TOKEN（不要在脚本里写死凭据）")
    sys.exit(1)

HEADERS = {
    "Content-Type": "application/json",
    # 按目标环境实际的鉴权头名称调整（常见：token / hm-token / Authorization）
    "token": TOKEN,
}


def call_get(path, params=None, label=""):
    """只读 GET 探针：完整打印响应原文并返回 JSON。"""
    url = BASE_URL + path
    resp = requests.get(url, params=params or {}, headers=HEADERS, timeout=40)
    print("=== [{label}] GET {path} -> HTTP {code} ===".format(label=label or path, path=path, code=resp.status_code))
    try:
        data = resp.json()
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return data
    except ValueError:
        print(resp.text[:2000])
        return None


def call_post(path, body=None, label=""):
    """只读语义的 POST 探针（如预览/校验类接口，不产生数据）。"""
    url = BASE_URL + path
    resp = requests.post(url, json=body or {}, headers=HEADERS, timeout=40)
    print("=== [{label}] POST {path} -> HTTP {code} ===".format(label=label or path, path=path, code=resp.status_code))
    try:
        data = resp.json()
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return data
    except ValueError:
        print(resp.text[:2000])
        return None


def save_evidence(obj, out_dir="."):
    """证据落盘（仓外目录），文件名带时间戳便于对比基线。"""
    stamp = time.strftime("%Y%m%d-%H%M%S")
    path = os.path.join(out_dir, "probe-evidence-{stamp}.json".format(stamp=stamp))
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
    print("[证据已落盘] {path}".format(path=path))


if __name__ == "__main__":
    # 示例：把下面的 path/params 换成你的目标接口。
    # 判包思路：先打一个"只有新包才有的表现"的只读探针，确认环境已含修复代码，
    # 再跑修复前的复现脚本对比基线；旧行为 = 判旧包记阻塞，不判失败。
    result = call_get("/your/api/path", params={"id": 1}, label="判包探针")
    save_evidence(result, out_dir=".")
