import sys
import time
import random
from loguru import logger
from config import LOGIN_WX_NICKNAME, MACHINE_CODE, TASK_INTERVAL
from api_client import client
from wechat_controller import wechat

# Setup logging
logger.add("wxrpa.log", rotation="10 MB", level="INFO")

def run_once():
    """执行一次任务检索和发送流程。"""
    # 0. 身份校验 (Identity Guard)
    if not wechat.verify_login(LOGIN_WX_NICKNAME):
        logger.info("程序检测到取消或校验失败，正在退出...")
        sys.exit(0)

    logger.info(f"正在为 {LOGIN_WX_NICKNAME} 检查待发送任务...")
    
    # 1. 同步状态 (心跳)
    client.sync_state(MACHINE_CODE, {
        "saler_weixin": LOGIN_WX_NICKNAME,
        "app_state": 1, 
        "wx_state": 1,
        "last_check": time.strftime('%Y-%m-%d %H:%M:%S')
    })
    
    # 2. 获取任务
    tasks = client.get_send_tasks(LOGIN_WX_NICKNAME, limit=5)
    if not tasks:
        logger.info("未发现待处理任务。")
        return

    logger.info(f"发现 {len(tasks)} 条任务。")
    
    # 3. 执行任务
    for task in tasks:
        task_id = task.get("id")
        receiver = task.get("receiver")
        message = task.get("message")
        
        logger.info(f"正在处理任务 {task_id}: 发送给 {receiver}")
        
        # 随机延迟，模拟真人操作
        # time.sleep(random.uniform(2, 5))
        
        # 处理不同类型的消息
        message = task.get("message")
        images = task.get("images") # 假设 API 可能返回一个路径列表
        
        success = True
        if message:
            success = success and wechat.send_message(receiver, message)
        
        if images:
            # 如果 images 是字符串（单图），转为列表
            if isinstance(images, str):
                images = [images]
            success = success and wechat.send_images(receiver, images)
        
        if success:
            logger.info(f"任务 {task_id} 发送成功。")
            client.update_task_status(task_id, state=1)
        else:
            logger.error(f"任务 {task_id} 发送失败。")
            client.update_task_status(task_id, state=2, error="微信操作失败")
            
        # 任务间的延迟
        time.sleep(random.uniform(3, 8))

def main():
    logger.info("正在启动微信群发助手...")
    logger.info(f"当前配置: 昵称={LOGIN_WX_NICKNAME}, 轮询间隔={TASK_INTERVAL}秒")
    
    try:
        while True:
            try:
                run_once()
            except Exception as e:
                logger.error(f"主循环异常: {e}")
            
            logger.debug(f"等待 {TASK_INTERVAL} 秒后进行下一次检查...")
            time.sleep(TASK_INTERVAL)
    except KeyboardInterrupt:
        logger.info("用户停止了程序。")
    finally:
        client.close()

if __name__ == "__main__":
    main()
