from loguru import logger
from config import LOGIN_WX_NICKNAME, API_BASE
from api_client import client

def test_api_fetch():
    """测试从服务端获取任务的功能。"""
    
    logger.info("API 接口连接测试启动...")
    logger.info(f"后端地址: {API_BASE}")
    logger.info(f"当前查询昵称: {LOGIN_WX_NICKNAME}")
    
    # 1. 尝试同步状态（心跳）
    logger.info("正在尝试发送同步信号（心跳）...")
    sync_success = client.sync_state("TEST_MACHINE", {
        "saler_weixin": LOGIN_WX_NICKNAME,
        "app_state": 1,
        "wx_state": 1,
        "note": "API 连接测试"
    })
    if sync_success:
        logger.success("状态同步接口测试 [成功]")
    else:
        logger.error("状态同步接口测试 [失败]，请检查 API_BASE 和网络连接")

    # 2. 尝试获取待发送任务
    logger.info(f"正在尝试获取 {LOGIN_WX_NICKNAME} 的待发送任务列表...")
    tasks = client.get_send_tasks(LOGIN_WX_NICKNAME, limit=5)
    
    if tasks is not None:
        logger.success(f"拉取任务接口测试 [成功]，共获取到 {len(tasks)} 条任务")
        if tasks:
            print("-" * 30)
            for idx, task in enumerate(tasks, 1):
                logger.info(f"任务 {idx}: ID={task.get('id')}, 接收者={task.get('receiver')}, 内容={task.get('message')}")
            print("-" * 30)
    else:
        logger.error("获取任务失败，接口返回异常")

if __name__ == "__main__":
    test_api_fetch()
