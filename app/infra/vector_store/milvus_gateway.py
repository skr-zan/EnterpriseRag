from app.infra.config.providers import infra_config
from app.shared.clients import get_milvus_client


class MilvusGateway:
    # 提供两个属性 集合名
    @property
    def chunk_collection_name(self):
        return infra_config.milvus_config.chunks_collection
    # 提供一个获取客户端
    @property
    def item_name_collection_name(self):
        return infra_config.milvus_config.item_name_collection

    @property
    def milvus_client(self):
        return get_milvus_client()

milvus_gateway = MilvusGateway()