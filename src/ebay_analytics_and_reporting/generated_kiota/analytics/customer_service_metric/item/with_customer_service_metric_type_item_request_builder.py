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
    from .item.with_evaluation_type_item_request_builder import WithEvaluation_typeItemRequestBuilder

class WithCustomer_service_metric_typeItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /customer_service_metric/{customer_service_metric_type}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCustomer_service_metric_typeItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/customer_service_metric/{customer_service_metric_type}", path_parameters)
    
    def by_evaluation_type(self,evaluation_type: str) -> WithEvaluation_typeItemRequestBuilder:
        """
        Gets an item from the ebay_analytics_and_reporting.generated_kiota.analytics.customer_service_metric.item.item collection
        param evaluation_type: Use this path parameter to specify the evaluation period to use for the performance metrics. See <a href="/develop/api/sell/analytics_api#sell-analytics_api-customer_service_metric-getcustomerservicemetric.evaluationtypeenum"> EvaluationTypeEnum</a> for more information on the supported values.
        Returns: WithEvaluation_typeItemRequestBuilder
        """
        if evaluation_type is None:
            raise TypeError("evaluation_type cannot be null.")
        from .item.with_evaluation_type_item_request_builder import WithEvaluation_typeItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["evaluation_type"] = evaluation_type
        return WithEvaluation_typeItemRequestBuilder(self.request_adapter, url_tpl_params)
    

