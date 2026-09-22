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
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.error import Error
    from ..models.error_message_v3 import ErrorMessageV3
    from ..models.find_seller_standards_profiles_response import FindSellerStandardsProfilesResponse
    from .item.with_program_item_request_builder import WithProgramItemRequestBuilder

class Seller_standards_profileRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /seller_standards_profile
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Seller_standards_profileRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/seller_standards_profile", path_parameters)
    
    def by_program(self,program: str) -> WithProgramItemRequestBuilder:
        """
        Gets an item from the ebay_analytics_and_reporting.generated_kiota.analytics.seller_standards_profile.item collection
        param program: This path parameter is used to specify the seller standards program for which metrics and metadata will be retrieved. <br><br>See <a href="/develop/api/sell/analytics_api#sell-analytics_api-seller_standards_profile-getsellerstandardsprofile.programenum">ProgramEnum</a> for a list of supported values.
        Returns: WithProgramItemRequestBuilder
        """
        if program is None:
            raise TypeError("program cannot be null.")
        from .item.with_program_item_request_builder import WithProgramItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["program"] = program
        return WithProgramItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[FindSellerStandardsProfilesResponse]:
        """
        This call retrieves all the standards profiles for the associated seller.  <br><br>A <i>standards profile </i> is a set of eBay seller metrics and the seller's associated compliance values (either <code>TOP_RATED</code>, <code>ABOVE_STANDARD</code>, or <code>BELOW_STANDARD</code>).  <br><br>A seller's multiple profiles are distinguished by two criteria, a "program" and a "cycle." A profile's <i>program </i> is one of three regions where the seller may have done business, or <code>PROGRAM_GLOBAL</code> to indicate all marketplaces where the seller has done business. The <i>cycle</i> value specifies whether the standards compliance values were determined at the last official eBay evaluation or at the time of the request.<br><br>For more information on the interpreting the response payload of this method, see <a href="/api-docs/sell/static/performance/seller-standards.html" target="_blank">Seller standards profile</a>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[FindSellerStandardsProfilesResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error
        from ..models.error_message_v3 import ErrorMessageV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": ErrorMessageV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.find_seller_standards_profiles_response import FindSellerStandardsProfilesResponse

        return await self.request_adapter.send_async(request_info, FindSellerStandardsProfilesResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This call retrieves all the standards profiles for the associated seller.  <br><br>A <i>standards profile </i> is a set of eBay seller metrics and the seller's associated compliance values (either <code>TOP_RATED</code>, <code>ABOVE_STANDARD</code>, or <code>BELOW_STANDARD</code>).  <br><br>A seller's multiple profiles are distinguished by two criteria, a "program" and a "cycle." A profile's <i>program </i> is one of three regions where the seller may have done business, or <code>PROGRAM_GLOBAL</code> to indicate all marketplaces where the seller has done business. The <i>cycle</i> value specifies whether the standards compliance values were determined at the last official eBay evaluation or at the time of the request.<br><br>For more information on the interpreting the response payload of this method, see <a href="/api-docs/sell/static/performance/seller-standards.html" target="_blank">Seller standards profile</a>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Seller_standards_profileRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Seller_standards_profileRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Seller_standards_profileRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Seller_standards_profileRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

