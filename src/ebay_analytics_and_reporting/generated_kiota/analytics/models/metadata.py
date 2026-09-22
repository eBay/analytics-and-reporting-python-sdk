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
    from .metadata_header import MetadataHeader
    from .metadata_record import MetadataRecord

@dataclass
class Metadata(AdditionalDataHolder, Parsable):
    """
    This type defines the metadata information of the report. This includes the headers and the individual metadata records.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The container that returns the <b>dimensionKeys</b> and <b>metrics</b> headers for the report.
    metadata_header: Optional[MetadataHeader] = None
    # A list of the individual report records.
    metadata_records: Optional[list[MetadataRecord]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Metadata:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Metadata
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Metadata()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .metadata_header import MetadataHeader
        from .metadata_record import MetadataRecord

        from .metadata_header import MetadataHeader
        from .metadata_record import MetadataRecord

        fields: dict[str, Callable[[Any], None]] = {
            "metadataHeader": lambda n : setattr(self, 'metadata_header', n.get_object_value(MetadataHeader)),
            "metadataRecords": lambda n : setattr(self, 'metadata_records', n.get_collection_of_object_values(MetadataRecord)),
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
        writer.write_object_value("metadataHeader", self.metadata_header)
        writer.write_collection_of_object_values("metadataRecords", self.metadata_records)
        writer.write_additional_data_value(self.additional_data)
    

