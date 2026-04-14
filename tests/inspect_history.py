import uiautomation as auto
import time
from loguru import logger

def inspect_history():
    logger.info("尝试搜索并展示聊天记录中的最新消息...")
    
    wx_window = auto.WindowControl(searchDepth=1, Name="微信")
    if not wx_window.Exists(0):
        for cls in ["Qt51514QWindowIcon", "mmui::MainWindow"]:
            wx_window = auto.WindowControl(searchDepth=1, ClassName=cls)
            if wx_window.Exists(0): break
            
    if not wx_window.Exists(0):
        logger.error("未找到微信窗口")
        return

    # 尝试寻找『消息』列表
    # 根据 Uielements.py，尝试找 control_type='List', Name='消息'
    msg_list = wx_window.ListControl(searchDepth=10, Name="消息")
    if not msg_list.Exists(2):
        # 尝试通过 ClassName
        msg_list = wx_window.ListControl(searchDepth=10, ClassName="mmui::StickyHeaderRecyclerListView")

    if msg_list.Exists(0):
        logger.success("找到消息列表容器！正在提取内容...")
        # 获取所有列表项
        items = msg_list.GetChildren()
        if not items:
            logger.warning("消息列表目前为空或不包含可识别子项。")
        else:
            for i, item in enumerate(items[-5:]): # 只看最后 5 条
                print(f"消息 [{i}]: {item.Name} | 类型: {item.ControlTypeName}")
    else:
        logger.error("在当前窗口中未探测到任何消息列表 (ListControl)。")
        logger.info("这确认了 4.1.8 版本可能完全隐藏了历史记录的 UIA 访问。")

if __name__ == "__main__":
    inspect_history()
