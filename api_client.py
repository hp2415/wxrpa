import httpx
from typing import Optional, Dict, Any, List
from loguru import logger
from config import API_BASE, API_KEY

class APIClient:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip("/")
        self.headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
        self.client = httpx.Client(timeout=30.0, headers=self.headers)

    def _request(self, method: str, path: str, **kwargs) -> Optional[Any]:
        url = f"{self.base_url}/{path.lstrip('/')}"
        try:
            resp = self.client.request(method, url, **kwargs)
            resp.raise_for_status()
            result = resp.json()
            if result.get("code") == 200:
                return result.get("data")
            else:
                logger.error(f"API 错误: {result.get('msg')} (状态码={result.get('code')})")
                return None
        except Exception as e:
            logger.error(f"请求失败: {url} - {e}")
            return None

    def get_send_tasks(self, login_wx_name: str, limit: int = 10) -> List[Dict[str, Any]]:
        params = {"login_wx_name": login_wx_name, "limit": limit}
        return self._request("GET", "/send_tasks", params=params) or []

    def update_task_status(self, task_id: int, state: int, error: str = "") -> bool:
        data = {"id": task_id, "state": state, "error": error}
        # 修改为使用 data= 以支持表单编码，与参考项目 w4.py 保持一致
        return self._request("PUT", "/update_send_tasks", data=data) is not None

    def sync_state(self, machine_code: str, data_dict: Dict[str, Any]) -> bool:
        import json
        json_str = json.dumps(data_dict, ensure_ascii=False)
        # 参考项目使用的是 data= 而不是 json=，即表单编码
        payload = {"machine_code": machine_code, "data": json_str}
        return self._request("PUT", "/update_redis", data=payload) is not None

    def close(self):
        self.client.close()

# Singleton instance
client = APIClient(API_BASE, API_KEY)
