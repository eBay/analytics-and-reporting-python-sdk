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
    from .ssp_data_type_enum import SspDataTypeEnum
    from .ssp_metric_threshold_lower_bound import SspMetric_thresholdLowerBound
    from .ssp_metric_threshold_upper_bound import SspMetric_thresholdUpperBound
    from .ssp_metric_value import SspMetric_value
    from .standards_level_enum import StandardsLevelEnum

@dataclass
class SspMetric(AdditionalDataHolder, Parsable):
    """
    A complex type that defines a single metric which is evaluated as a part of a seller's standards profile.  <br><br>For the specified metric, the <code>metricKey</code> value is its name and the <code>level</code> specifies how the seller is doing meeting eBay's standards for that metric (either <code>TOP_RATED</code>, <code>ABOVE_STANDARD</code>, or <code>BELOW_STANDARD</code>). The metric's <code>value</code> is the absolute number of the metric's value for the associated seller. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The seller level for this metric, which indicates how well the seller is doing in meeting eBay's standards for this metric. Possible values are <code>TOP_RATED</code>, <code>ABOVE_STANDARD</code>, and <code>BELOW_STANDARD</code>.
    level: Optional[StandardsLevelEnum] = None
    # The end date and time, in ISO 8601 format, when the seller was evaluated for this metric.
    lookback_end_date: Optional[str] = None
    # The start date and time, in ISO 8601 format, when the seller was evaluated for this metric.
    lookback_start_date: Optional[str] = None
    # An internal key string specifying a metric. These are short, abbreviated, strings such as <code>MIN_TXN_COUNT</code>.
    metric_key: Optional[str] = None
    # A descriptive name for the metric. For example, "Transaction defect rate." This value is localized according to the value of the <b>X-EBAY-C-MARKETPLACE-ID</b> request header.
    name: Optional[str] = None
    # Specifies the lowest number <b>value</b> can be and still qualify for the currently assigned seller level.  <br><br>For example, if a seller is assigned the level <code>ABOVE_STANDARD</code> for the <b>ROCKS_INVENTORY</b> metric, and <b>thresholdLowerBound</b> is set to <code>10</code>, having fewer than 10 rocks in inventory would result in the seller dropping a level to <code>BELOW_STANDARD</code>. See <code>thresholdMetaData</code> to determine if the lower bound value is inclusive or exclusive.  <br><br>The lower bound value is optional. For example, if the seller is below standard for this metric, there is no value they can go below for it to further lower their compliance level. Note that each program can have different metric-threshold levels.<br><br><span class="tablenote"><b>Note:</b> Depending on the metric being returned, this field can be returned as an Integer, Boolean, Amount, Fraction, or Double.</span>
    threshold_lower_bound: Optional[SspMetric_thresholdLowerBound] = None
    # An expression that indicates the inclusive and exclusive characteristics of the upper and lower threshold boundaries.  <br><br>A metric's <b>thresholdLowerBound</b> and <b>thresholdUpperBound</b> values specify the boundary values that define the current standard compliance level (<code>TOP_RATED</code>, <code>ABOVE_STANDARD</code>, or <code>BELOW_STANDARD</code>). The <b>thresholdMetaData</b> value consists of two values separated by a comma, which are bounded by either a parenthesis or a square bracket. A parenthesis indicates the adjacent value is exclusive while a square bracket indicates the adjacent value is inclusive (exclusive values are not included in the range while inclusive values are included). The metadata values are either <code>UPPER</code> or <code>LOWER</code> and these values can be in any order to indicate the characteristics of the metric. <br><br>For example, suppose a seller's level is <code>ABOVE_STANDARD</code>, the lower boundary is <code>200</code>, the upper boundary is <code>300</code>, and the value for this field is <code>(LOWER, UPPER]</code>. This indicates that as long as the value for this metric is an integer from 201 (excluding 200) to 300 (including 300), the metric level is above standard. With this, if the seller wants to get a <code>TOP_RATED</code> rating for this metric, they'll have to increase their value to at least 301.
    threshold_meta_data: Optional[str] = None
    # Specifies the highest number <b>value</b> can be and still qualify for the currently assigned seller level.  <br><br>For example, if a seller is assigned the level <code>ABOVE_STANDARD</code> for the <b>ROCKS_INVENTORY</b> metric, and the <b>thresholdUpperBound</b> is set to <code>20</code>, having more than 20 rocks in inventory would result in the seller rising a lever, to <code>TOP_RATED</code>. See <code>thresholdMetaData</code> to determine if the upper bound value is inclusive or exclusive.  <br><br>The upper bound value is optional. For example, if the seller is top rated for this metric, there is no value they can go above for it to further raise their compliance level. Note that each program can have different metric-threshold levels.<br><br><span class="tablenote"><b>Note:</b> Depending on the metric being returned, this field can be returned as an Integer, Boolean, Amount, Fraction, or Double.</span>
    threshold_upper_bound: Optional[SspMetric_thresholdUpperBound] = None
    # Indicates the data type of the returned metric. Possible values are: <code>AMOUNT</code>, <code>BOOLEAN</code>, <code>DATE</code>, <code>FRACTION</code>, <code>NUMBER</code>, and <code>STRING</code>.
    type: Optional[SspDataTypeEnum] = None
    # The seller's calculated value, or score, for the metric.<br><br><span class="tablenote"><b>Note:</b> Depending on the metric being returned, this field can be returned as an Integer, Boolean, Fraction, or Amount.</span>
    value: Optional[SspMetric_value] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SspMetric:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SspMetric
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SspMetric()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ssp_data_type_enum import SspDataTypeEnum
        from .ssp_metric_threshold_lower_bound import SspMetric_thresholdLowerBound
        from .ssp_metric_threshold_upper_bound import SspMetric_thresholdUpperBound
        from .ssp_metric_value import SspMetric_value
        from .standards_level_enum import StandardsLevelEnum

        from .ssp_data_type_enum import SspDataTypeEnum
        from .ssp_metric_threshold_lower_bound import SspMetric_thresholdLowerBound
        from .ssp_metric_threshold_upper_bound import SspMetric_thresholdUpperBound
        from .ssp_metric_value import SspMetric_value
        from .standards_level_enum import StandardsLevelEnum

        fields: dict[str, Callable[[Any], None]] = {
            "level": lambda n : setattr(self, 'level', n.get_enum_value(StandardsLevelEnum)),
            "lookbackEndDate": lambda n : setattr(self, 'lookback_end_date', n.get_str_value()),
            "lookbackStartDate": lambda n : setattr(self, 'lookback_start_date', n.get_str_value()),
            "metricKey": lambda n : setattr(self, 'metric_key', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "thresholdLowerBound": lambda n : setattr(self, 'threshold_lower_bound', n.get_object_value(SspMetric_thresholdLowerBound)),
            "thresholdMetaData": lambda n : setattr(self, 'threshold_meta_data', n.get_str_value()),
            "thresholdUpperBound": lambda n : setattr(self, 'threshold_upper_bound', n.get_object_value(SspMetric_thresholdUpperBound)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(SspDataTypeEnum)),
            "value": lambda n : setattr(self, 'value', n.get_object_value(SspMetric_value)),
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
        writer.write_enum_value("level", self.level)
        writer.write_str_value("lookbackEndDate", self.lookback_end_date)
        writer.write_str_value("lookbackStartDate", self.lookback_start_date)
        writer.write_str_value("metricKey", self.metric_key)
        writer.write_str_value("name", self.name)
        writer.write_object_value("thresholdLowerBound", self.threshold_lower_bound)
        writer.write_str_value("thresholdMetaData", self.threshold_meta_data)
        writer.write_object_value("thresholdUpperBound", self.threshold_upper_bound)
        writer.write_enum_value("type", self.type)
        writer.write_object_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

