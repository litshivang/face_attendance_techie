import py_eureka_client.eureka_client as eureka_client
from app.core.config import settings


async def register_with_eureka():
    
    await eureka_client.init_async(
        eureka_server=settings.EUREKA_SERVER,
        app_name=settings.SERVICE_NAME,
        instance_port=settings.SERVICE_PORT
    )

async def stop_eureka():
    try:
        await eureka_client.stop_async()
    except Exception:
        pass
    


# instance_ip="your_ip", # local testing      