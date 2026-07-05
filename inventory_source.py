from typing import Any
import os
import requests
from asset import Asset

NETBOX_API_URL = "https://my.api.mockaroo.com/ironclad/netbox/inventory.json"
QUALYS_API_URL = "https://my.api.mockaroo.com/ironclad/qualys/inventory.json"
CROWDSTRIKE_API_URL = "https://my.api.mockaroo.com/ironclad/crowdstrike/inventory.json"


class InventorySource:
    name: str = "base"

    def __init__(self, api_url: str):
        self.api_url = api_url

    def fetch_raw(self):
        headers = {
            "X-API-Key": os.environ.get("API_KEY")
        }
        r = requests.get(self.api_url, headers=headers, timeout=10)
        if r.status_code != 200:
            raise RuntimeError(
                f"{self.name} fetch failed ({r.status_code}): {r.text[:200]}")
        data = r.json()
        if not isinstance(data, list):
            raise RuntimeError(
                f"{self.name} returned unexpected JSON (expected list).")
        return data

    def normalize(self, record: dict[str, Any]) -> Asset:
        raise NotImplementedError

    def fetch_assets(self) -> list[Asset]:
        raw = self.fetch_raw()
        results = []
        for each_record in raw:
            results.append(self.normalize(each_record))

        return results


class NetboxInventorySource(InventorySource):
    name = "netbox"

    def normalize(self, record: dict[str, Any]) -> Asset:
        return Asset(
            asset_id=str(record.get("id")),
            hostname=str(record.get("device_name")),
            ip_address=record.get("primary_ip"),
            os=record.get("platform"),
            environment=record.get("environment"),
            owner_context=record.get("tenant"),
            source=self.name,
            raw=record,
        )


class QualysInventorySource(InventorySource):
    name = "qualys"

    def normalize(self, record: dict[str, Any]) -> Asset:

        return Asset(
            asset_id=str(record.get("asset_id")),
            hostname=str(record.get("hostname")),
            ip_address=record.get("ip_address"),
            os=record.get("operating_system"),
            environment=record.get("asset_group"),
            owner_context=None,
            source=self.name,
            raw=record,
        )


class CrowdstrikeInventorySource(InventorySource):
    name = "crowdstrike"

    def normalize(self, record: dict[str, Any]) -> Asset:

        return Asset(
            asset_id=str(record.get("sensor_id")),
            hostname=str(record.get("hostname")),
            ip_address=record.get("local_ip"),
            os=record.get("os_version"),
            environment=None,
            owner_context=record.get("logged_in_user"),
            source=self.name,
            raw=record,
        )


def quick_test():
    sources = {
        "netbox": NetboxInventorySource(NETBOX_API_URL),
        "qualys": QualysInventorySource(QUALYS_API_URL),
        "crowdstrike": CrowdstrikeInventorySource(CROWDSTRIKE_API_URL),
    }

    for name, src in sources.items():
        assets = src.fetch_assets()
        print(f"\n{name}: pulled {len(assets)} assets")
        for a in assets[:3]:
            print(" ", a.summary())


if __name__ == "__main__":
    quick_test()
