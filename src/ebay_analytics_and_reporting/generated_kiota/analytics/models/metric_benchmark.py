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
    from .benchmark_metadata import BenchmarkMetadata
    from .benchmark_type_enum import BenchmarkTypeEnum
    from .rating_adjustment_type_enum import RatingAdjustmentTypeEnum
    from .rating_type_enum import RatingTypeEnum

@dataclass
class MetricBenchmark(AdditionalDataHolder, Parsable):
    """
    This complex type defines the benchmark data, which includes the <b>average</b> value of the metric for the group (the benchmark) and the seller's overall <b>rating</b> when compared to the benchmark.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If this field is present, it indicates that the rating given to the seller was "adjusted" for one reason or another.  <br><br>If eBay determines that the normal rating of a seller is impacted by circumstances beyond their control, they can issue an override to adjust the rating given to the seller.
    adjustment: Optional[RatingAdjustmentTypeEnum] = None
    # This field returns the "basis" by which the benchmark is calculated for the customer service metric type. <br><br>Currently, the only supported basis is <code>PEER_BENCHMARK</code>.
    basis: Optional[BenchmarkTypeEnum] = None
    # This field contains the benchmark data.
    metadata: Optional[BenchmarkMetadata] = None
    # This field returns seller's rating for the customer service metric.  <br><br>The rating is set to a value that equals the relative deviation between the seller's metric value and the benchmark value for the customer service metric.  <br><br>Deviation values range from <code>LOW</code> to <code>VERY HIGH</code>, and the lower the deviation, the better the seller rating.
    rating: Optional[RatingTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MetricBenchmark:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MetricBenchmark
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MetricBenchmark()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .benchmark_metadata import BenchmarkMetadata
        from .benchmark_type_enum import BenchmarkTypeEnum
        from .rating_adjustment_type_enum import RatingAdjustmentTypeEnum
        from .rating_type_enum import RatingTypeEnum

        from .benchmark_metadata import BenchmarkMetadata
        from .benchmark_type_enum import BenchmarkTypeEnum
        from .rating_adjustment_type_enum import RatingAdjustmentTypeEnum
        from .rating_type_enum import RatingTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adjustment": lambda n : setattr(self, 'adjustment', n.get_enum_value(RatingAdjustmentTypeEnum)),
            "basis": lambda n : setattr(self, 'basis', n.get_enum_value(BenchmarkTypeEnum)),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(BenchmarkMetadata)),
            "rating": lambda n : setattr(self, 'rating', n.get_enum_value(RatingTypeEnum)),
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
        writer.write_enum_value("adjustment", self.adjustment)
        writer.write_enum_value("basis", self.basis)
        writer.write_object_value("metadata", self.metadata)
        writer.write_enum_value("rating", self.rating)
        writer.write_additional_data_value(self.additional_data)
    

