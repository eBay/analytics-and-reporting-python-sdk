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
    from .value import Value

@dataclass
class MetadataRecord(AdditionalDataHolder, Parsable):
    """
    A complex type that defines the data records returned in the report.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of data in a row returned in the traffic report. The data in each of the cells match the labels in headers of the report.
    metadata_values: Optional[list[Value]] = None
    # The value of the key on which the report is based. <br><br>For example, if the key is the listing ID, the value of this container could be: <br><br><code>"value": {<br>&nbsp;&nbsp;"value": "142133954229",<br>&nbsp;&nbsp;"applicable": true<br>}</code>
    value: Optional[Value] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MetadataRecord:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MetadataRecord
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MetadataRecord()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .value import Value

        from .value import Value

        fields: dict[str, Callable[[Any], None]] = {
            "metadataValues": lambda n : setattr(self, 'metadata_values', n.get_collection_of_object_values(Value)),
            "value": lambda n : setattr(self, 'value', n.get_object_value(Value)),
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
        writer.write_collection_of_object_values("metadataValues", self.metadata_values)
        writer.write_object_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

