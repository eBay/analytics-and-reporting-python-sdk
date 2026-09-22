# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_customer_service_metric_type_item_request_builder import WithCustomer_service_metric_typeItemRequestBuilder

class Customer_service_metricRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /customer_service_metric
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Customer_service_metricRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/customer_service_metric", path_parameters)
    
    def by_customer_service_metric_type(self,customer_service_metric_type: str) -> WithCustomer_service_metric_typeItemRequestBuilder:
        """
        Gets an item from the ebay_analytics_and_reporting.generated_kiota.analytics.customer_service_metric.item collection
        param customer_service_metric_type: Use this path parameter to specify the type of customer service metrics and benchmark data you want returned for the seller. Supported types are:<br> <ul><li><code>ITEM_NOT_AS_DESCRIBED</code></li><li><code>ITEM_NOT_RECEIVED</code></li></ul>
        Returns: WithCustomer_service_metric_typeItemRequestBuilder
        """
        if customer_service_metric_type is None:
            raise TypeError("customer_service_metric_type cannot be null.")
        from .item.with_customer_service_metric_type_item_request_builder import WithCustomer_service_metric_typeItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["customer_service_metric_type"] = customer_service_metric_type
        return WithCustomer_service_metric_typeItemRequestBuilder(self.request_adapter, url_tpl_params)
    

