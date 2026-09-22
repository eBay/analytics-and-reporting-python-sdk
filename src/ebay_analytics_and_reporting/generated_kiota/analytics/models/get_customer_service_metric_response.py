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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .dimension_metric import DimensionMetric
    from .evaluation_cycle import EvaluationCycle
    from .marketplace_id_enum import MarketplaceIdEnum

@dataclass
class GetCustomerServiceMetricResponse(AdditionalDataHolder, Parsable):
    """
    This complex data type defines the response data that is returned from a request to <b>getCustomerServiceMetric</b>.  <br><br>The <b>dimensionMetrics</b> object contains the details of the dimension being measured and the calculated customer service metric values. <br><br>The <b>evaluationCycle</b> defines the period used to calculate the metric values.  <br><br>The <b>marketplaceId</b> is the eBay marketplace for which the metrics are being considered.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides a seller's customer service <b>metric</b> performance for a given <b>dimension</b>.  <br><br>In the <b>getCustomerServiceMetric</b> request, specify values for the following request parameters to control the returned dimension and the associated metric values: <ul><li> <b>customer_service_metric_type</b></li> <li><b>evaluation_type</b></li> <li><b>evaluation_marketplace_id</b></li></ul>
    dimension_metrics: Optional[list[DimensionMetric]] = None
    # This complex type defines the evaluation type (<code>CURRENT</code> or <code>PROJECTED</code>) and the transaction lookback period used to calculate the seller's customer service metric.
    evaluation_cycle: Optional[EvaluationCycle] = None
    # The eBay marketplace ID of the marketplace upon which the customer service metric evaluation is based.  <br><br>The <b>customer_service_metric</b> resource supports a limited set of marketplaces. For a complete list of the supported marketplaces, please see the <a href="https://www.ebay.com/help/policies/selling-policies/seller-performance-policy/service-metrics-policy?id=4769#section2" title="eBay Help pages" target="_blank">Service metrics policy</a> page.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetCustomerServiceMetricResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetCustomerServiceMetricResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetCustomerServiceMetricResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dimension_metric import DimensionMetric
        from .evaluation_cycle import EvaluationCycle
        from .marketplace_id_enum import MarketplaceIdEnum

        from .dimension_metric import DimensionMetric
        from .evaluation_cycle import EvaluationCycle
        from .marketplace_id_enum import MarketplaceIdEnum

        fields: dict[str, Callable[[Any], None]] = {
            "dimensionMetrics": lambda n : setattr(self, 'dimension_metrics', n.get_collection_of_object_values(DimensionMetric)),
            "evaluationCycle": lambda n : setattr(self, 'evaluation_cycle', n.get_object_value(EvaluationCycle)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("dimensionMetrics", self.dimension_metrics)
        writer.write_object_value("evaluationCycle", self.evaluation_cycle)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_additional_data_value(self.additional_data)
    

