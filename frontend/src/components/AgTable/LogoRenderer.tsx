import { CustomCellRendererProps } from "ag-grid-react"; // React Data Grid Component

import React from "react";

const LogoRenderer = (params: CustomCellRendererProps) => (
  <span
    
  >
    {params.value && (
      <img
      loading="lazy"
        alt={`${params.value} Flag`}
        src={`${params.value.toLowerCase()}`}
        className="logo"
      />
    )}
  </span>
)
export default LogoRenderer;