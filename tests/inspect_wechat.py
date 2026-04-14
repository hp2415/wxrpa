import uiautomation as auto
import time

def dump_tree(control, depth=0, max_depth=5):
    if depth > max_depth:
        return

    indent = "  " * depth
    try:
        name = control.Name
        auto_id = control.AutomationId
        cls = control.ClassName
        type_name = control.ControlTypeName
        print(f"{indent}类型: {type_name} | 名称: '{name}' | ID: '{auto_id}' | 类名: {cls}")
        
        # 递归遍历子节点
        for child in control.GetChildren():
            dump_tree(child, depth + 1, max_depth)
    except Exception:
        pass

def inspect():
    print("正在查找微信窗口...")
    # 尝试多种方式找到窗口
    wx_window = None
    for cls in ["mmui::MainWindow", "Qt6QWindowIcon", "Qt51514QWindowIcon"]:
        wx_window = auto.WindowControl(searchDepth=1, ClassName=cls)
        if wx_window.Exists(0):
            break
            
    if not wx_window or not wx_window.Exists(0):
        wx_window = auto.WindowControl(searchDepth=1, Name="微信")

    if not wx_window.Exists(0):
        print("未找到微信窗口。")
        return

    print(f"找到窗口: {wx_window.Name} [{wx_window.ClassName}]")
    wx_window.SetActive()
    time.sleep(1)

    print("\n--- 深度遍历结果 (前 5 层) ---")
    dump_tree(wx_window, 0, 5)

if __name__ == "__main__":
    inspect()
