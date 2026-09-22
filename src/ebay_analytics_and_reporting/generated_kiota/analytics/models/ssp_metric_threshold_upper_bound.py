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

@dataclass
class SspMetric_thresholdUpperBound(AdditionalDataHolder, Parsable):
    """
    Specifies the highest number <b>value</b> can be and still qualify for the currently assigned seller level.  <br><br>For example, if a seller is assigned the level <code>ABOVE_STANDARD</code> for the <b>ROCKS_INVENTORY</b> metric, and the <b>thresholdUpperBound</b> is set to <code>20</code>, having more than 20 rocks in inventory would result in the seller rising a lever, to <code>TOP_RATED</code>. See <code>thresholdMetaData</code> to determine if the upper bound value is inclusive or exclusive.  <br><br>The upper bound value is optional. For example, if the seller is top rated for this metric, there is no value they can go above for it to further raise their compliance level. Note that each program can have different metric-threshold levels.<br><br><span class="tablenote"><b>Note:</b> Depending on the metric being returned, this field can be returned as an Integer, Boolean, Amount, Fraction, or Double.</span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SspMetric_thresholdUpperBound:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SspMetric_thresholdUpperBound
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SspMetric_thresholdUpperBound()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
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
        writer.write_additional_data_value(self.additional_data)
    

