from .network import Network
from .orders import OrderService
from .pricing import PricingService
from .repository import InMemoryOrderRepository


def build_service(data_file=None):
    network = Network.load(data_file) if data_file else Network.load()
    repository = InMemoryOrderRepository(network.customers)
    return OrderService(repository, PricingService(network), network)
