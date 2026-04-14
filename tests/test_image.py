import os
import time
from loguru import logger
from wechat_controller import wechat

def test_send_image():
    """测试发送本地图片功能（绕过 API）。"""
    
    logger.info("微信图片发送功能独立测试启动...")
    
    # 查找 media 文件夹下的图片
    media_dir = "media"
    if not os.path.exists(media_dir):
        os.makedirs(media_dir)
        logger.warning(f"目录 {media_dir} 不存在，已自动创建。请放入图片后重试。")
        return

    images = [os.path.join(media_dir, f) for f in os.listdir(media_dir) 
              if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    
    if not images:
        logger.error(f"在 {media_dir} 文件夹中未找到任何图片文件！")
        logger.info("请至少放入一张图片（如 test.jpg）到 media 文件夹中。")
        return

    # 测试参数
    test_receiver = "文件传输助手"
    logger.info(f"测试计划: 发送 {len(images)} 张图片给 '{test_receiver}'")
    
    print("-" * 30)
    print("请确保微信没有被最小化...")
    time.sleep(2)
    
    # 测试单图或多图（这里直接发送发现的所有图）
    success = wechat.send_images(test_receiver, images)
    
    if success:
        logger.success(f"图片发送成功！")
    else:
        logger.error("图片发送失败！")

if __name__ == "__main__":
    test_send_image()
