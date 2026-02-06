import subprocess

# よく使う拡張子をリストに設定
extensions = ["py", "js", "ts", "html", "css", "json", "c", "cpp", "h", "rb", "md", "sh", "txt", "yaml", "kt", "hpp", "xml", "properties", "kts", "yml"]

# ループで一括適用
for ext in extensions:
    result = subprocess.run(["duti", "-s", "com.microsoft.VSCode", f".{ext}", "all"], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"✓ .{ext} を VS Code に設定しました")
    else:
        print(f"✗ .{ext} の設定に失敗: {result.stderr.strip()}")
