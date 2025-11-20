#!/usr/bin/env python3
import json
import subprocess
import sys
import time

def test_mcp_tools():
    """测试MCP服务器的工具列表"""
    
    # 启动MCP服务器
    process = subprocess.Popen(
        [sys.executable, "mcp_server.py", "--stdio"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    try:
        # 发送初始化请求
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "roots": {
                        "listChanged": True
                    },
                    "sampling": {}
                },
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        process.stdin.write(json.dumps(init_request) + "\n")
        process.stdin.flush()
        
        # 等待响应
        time.sleep(2)
        
        # 发送tools/list请求
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        process.stdin.write(json.dumps(tools_request) + "\n")
        process.stdin.flush()
        
        # 等待响应
        time.sleep(2)
        
        # 读取所有输出
        stdout, stderr = process.communicate(timeout=5)
        
        print("STDOUT:")
        print(stdout)
        print("\nSTDERR:")
        print(stderr)
        
        # 检查是否有工具列表
        if "tools" in stdout or "capture_live_traffic" in stdout:
            print("\n✅ 测试成功！MCP服务器可以正常调用list_tools")
            return True
        else:
            print("\n❌ 测试失败：未找到工具列表")
            return False
            
    except Exception as e:
        print(f"\n❌ 测试失败：{e}")
        return False
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait()

if __name__ == "__main__":
    success = test_mcp_tools()
    sys.exit(0 if success else 1)