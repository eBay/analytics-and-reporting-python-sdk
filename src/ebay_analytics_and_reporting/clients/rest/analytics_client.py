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
"""Typed Analytics REST wrapper.

One method per operationId, delegating to the generated Kiota
`AnalyticsApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.analytics_and_reporting_configuration import (
    AnalyticsAndReportingConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.analytics.analytics_api_client import AnalyticsApiClient
from ...generated_kiota.analytics.customer_service_metric.item.item.with_evaluation_type_item_request_builder import (
    WithEvaluation_typeItemRequestBuilder,
)
from ...generated_kiota.analytics.traffic_report.traffic_report_request_builder import (
    Traffic_reportRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.analytics.models.find_seller_standards_profiles_response import (
        FindSellerStandardsProfilesResponse,
    )
    from ...generated_kiota.analytics.models.get_customer_service_metric_response import (
        GetCustomerServiceMetricResponse,
    )
    from ...generated_kiota.analytics.models.report import Report
    from ...generated_kiota.analytics.models.standards_profile import StandardsProfile

class AnalyticsClient(KiotaRestClient):
    def __init__(self, kiota: AnalyticsApiClient, config: AnalyticsAndReportingConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_customer_service_metric(
        self,
        customer_service_metric_type: str,
        evaluation_type: str,
        *,
        evaluation_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCustomerServiceMetricResponse"]:
        query_parameters = WithEvaluation_typeItemRequestBuilder.WithEvaluation_typeItemRequestBuilderGetQueryParameters(evaluation_marketplace_id=evaluation_marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.customer_service_metric.by_customer_service_metric_type(customer_service_metric_type).by_evaluation_type(evaluation_type).get(request_configuration=config),
        )

    async def find_seller_standards_profiles(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["FindSellerStandardsProfilesResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.seller_standards_profile.get(request_configuration=config),
        )

    async def get_seller_standards_profile(
        self,
        program: str,
        cycle: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["StandardsProfile"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.seller_standards_profile.by_program(program).by_cycle(cycle).get(request_configuration=config),
        )

    async def get_traffic_report(
        self,
        *,
        dimension: Optional[str] = None,
        filter: Optional[str] = None,
        metric: Optional[str] = None,
        sort: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Report"]:
        query_parameters = Traffic_reportRequestBuilder.Traffic_reportRequestBuilderGetQueryParameters(dimension=dimension, filter=filter, metric=metric, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.traffic_report.get(request_configuration=config),
        )

