import time
from loguru import logger
from wechat_controller import wechat

def test_wechat_send():
    """测试微信发送功能（绕过 API）。"""
    
    # 请确保微信已登录且窗口可见
    logger.info("微信群发功能独立测试启动...")
    
    # 测试参数列表
    test_targets = [
        {"name": "文件传输助手", "msg": "测试消息 1 - 文件助手"},
        {"name": "cts", "msg": "测试消息 2 - 发送给 cts"}
    ]
    
    print("-" * 30)
    print("请确保微信没有被最小化...")
    time.sleep(2)
    
    for target in test_targets:
        receiver = target["name"]
        content = f"{target['msg']} ({time.strftime('%H:%M:%S')})"
        
        logger.info(f"正在进行测试: 发送给 '{receiver}'，内容: '{content}'")
        
        success = wechat.send_message(receiver, content)
        
        if success:
            logger.success(f"发送至 {receiver} 成功！")
        else:
            logger.error(f"发送至 {receiver} 失败！")
            
        # 模拟群发间隔
        if target != test_targets[-1]:
            logger.info("等候 3 秒进行下一个发送...")
            time.sleep(3)

    logger.info("所有群发测试完成。")

if __name__ == "__main__":
    test_wechat_send()
