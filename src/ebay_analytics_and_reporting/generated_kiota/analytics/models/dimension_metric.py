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
    from .api_metric import ApiMetric
    from .dimension import Dimension

@dataclass
class DimensionMetric(AdditionalDataHolder, Parsable):
    """
    This complex type defines a the customer service metrics and seller benchmark performance related to a given dimension.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type defines the "dimension," or attributes, against which the associated customer service metric values and benchmark ratings are based.  <br><br>The <b>dimensionKey</b> value is set according to the <b>customer_service_metric_type</b> request parameter and the values in the associated <b>name</b>/<b>value</b> pairs relate to the <b>dimensionKey</b> that's being used to calculate the benchmark rating.
    dimension: Optional[Dimension] = None
    # This is a list of <b>Metric</b> elements where each element contains data and information related to the transactions grouped by the associated <b>dimension</b>.
    metrics: Optional[list[ApiMetric]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DimensionMetric:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DimensionMetric
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DimensionMetric()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .api_metric import ApiMetric
        from .dimension import Dimension

        from .api_metric import ApiMetric
        from .dimension import Dimension

        fields: dict[str, Callable[[Any], None]] = {
            "dimension": lambda n : setattr(self, 'dimension', n.get_object_value(Dimension)),
            "metrics": lambda n : setattr(self, 'metrics', n.get_collection_of_object_values(ApiMetric)),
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
        writer.write_object_value("dimension", self.dimension)
        writer.write_collection_of_object_values("metrics", self.metrics)
        writer.write_additional_data_value(self.additional_data)
    

