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
    from .item.with_cycle_item_request_builder import WithCycleItemRequestBuilder

class WithProgramItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /seller_standards_profile/{program}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithProgramItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/seller_standards_profile/{program}", path_parameters)
    
    def by_cycle(self,cycle: str) -> WithCycleItemRequestBuilder:
        """
        Gets an item from the ebay_analytics_and_reporting.generated_kiota.analytics.seller_standards_profile.item.item collection
        param cycle: This path parameter is used to specify the cycle for which metrics and metadata will be retrieved.<br><br>See <a href="/develop/api/sell/analytics_api#sell-analytics_api-seller_standards_profile-getsellerstandardsprofile.cycletypeenum">CycleTypeEnum</a> for a list of supported values.
        Returns: WithCycleItemRequestBuilder
        """
        if cycle is None:
            raise TypeError("cycle cannot be null.")
        from .item.with_cycle_item_request_builder import WithCycleItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["cycle"] = cycle
        return WithCycleItemRequestBuilder(self.request_adapter, url_tpl_params)
    

