import os
import time
from loguru import logger
from wechat_controller import wechat

def test_full_send():
    """综合测试：发送一段文字后跟着一组图片。"""
    
    logger.info("微信『文字+图片』综合测试启动...")
    
    # 1. 准备图片
    media_dir = "media"
    images = [os.path.join(media_dir, f) for f in os.listdir(media_dir) 
              if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    
    # 2. 测试参数
    test_receiver = "文件传输助手"
    test_text = f"这是综合测试的第一部分：文字信息 ({time.strftime('%H:%M:%S')})"
    
    logger.info(f"测试计划: 发送给 '{test_receiver}'")
    logger.info(f"- 文字: {test_text}")
    logger.info(f"- 图片: {len(images)} 张")
    
    print("-" * 30)
    print("请确保微信没有被最小化...")
    time.sleep(2)
    
    # 执行发送
    success = True
    
    # A. 发送文字
    logger.info("1. 正在发送文字...")
    if not wechat.send_message(test_receiver, test_text):
        success = False
        logger.error("文字发送失败")
    
    # B. 等待一小会，模拟自然衔接
    time.sleep(1)
    
    # C. 发送图片
    if images:
        logger.info("2. 正在发送图片...")
        if not wechat.send_images(test_receiver, images):
            success = False
            logger.error("图片发送失败")
    else:
        logger.warning("未找到图片，跳过图片发送环节")
    
    if success:
        logger.success("综合发送测试 [成功]！")
    else:
        logger.error("综合发送测试 [失败]，请检查日志。")

if __name__ == "__main__":
    test_full_send()
