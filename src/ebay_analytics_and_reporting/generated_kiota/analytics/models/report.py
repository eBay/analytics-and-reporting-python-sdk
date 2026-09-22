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
    from .error_detail_v3 import ErrorDetailV3
    from .header import Header
    from .metadata import Metadata
    from .record import Record

@dataclass
class Report(AdditionalDataHolder, Parsable):
    """
    The complex type that defines that defines the report.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A complex type containing the header of the report and the type of data containted in the rows of the report.
    dimension_metadata: Optional[list[Metadata]] = None
    # The time stamp is formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" target="_blank">ISO 8601</a> string, which is based on the 24-hour Universal Coordinated Time (UTC) clock.  <br><br>If you specify an end date that is beyond the <b>lastUpdatedDate</b> value, eBay returns a report that contains data only up to the lastUpdateDate date. <br><br><b>Format:</b> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><b>Example:</b> <code>2018-08-20T07:09:00.000Z</code>
    end_date: Optional[str] = None
    # A complex type containing the header for the report.
    header: Optional[Header] = None
    # The date and time, in ISO 8601 format, that indicates the last time the data returned in the report was updated.
    last_updated_date: Optional[str] = None
    # A complex type containing the individual data records for the traffic report.
    records: Optional[list[Record]] = None
    # The start date of the date range used to calculate the report, in ISO 8601 format.
    start_date: Optional[str] = None
    # An array of any process errors or warnings that were generated during the processing of the call processing.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Report:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Report
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Report()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .header import Header
        from .metadata import Metadata
        from .record import Record

        from .error_detail_v3 import ErrorDetailV3
        from .header import Header
        from .metadata import Metadata
        from .record import Record

        fields: dict[str, Callable[[Any], None]] = {
            "dimensionMetadata": lambda n : setattr(self, 'dimension_metadata', n.get_collection_of_object_values(Metadata)),
            "endDate": lambda n : setattr(self, 'end_date', n.get_str_value()),
            "header": lambda n : setattr(self, 'header', n.get_object_value(Header)),
            "lastUpdatedDate": lambda n : setattr(self, 'last_updated_date', n.get_str_value()),
            "records": lambda n : setattr(self, 'records', n.get_collection_of_object_values(Record)),
            "startDate": lambda n : setattr(self, 'start_date', n.get_str_value()),
            "warnings": lambda n : setattr(self, 'warnings', n.get_collection_of_object_values(ErrorDetailV3)),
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
        writer.write_collection_of_object_values("dimensionMetadata", self.dimension_metadata)
        writer.write_str_value("endDate", self.end_date)
        writer.write_object_value("header", self.header)
        writer.write_str_value("lastUpdatedDate", self.last_updated_date)
        writer.write_collection_of_object_values("records", self.records)
        writer.write_str_value("startDate", self.start_date)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

