import React, { useContext, useState } from "react";
import { useTheme } from "@mui/material";
import { AgGridReact, AgGridReactProps } from "ag-grid-react"; // React Data Grid Component
import { useQuery } from "react-query";
import { ColDef } from "ag-grid-community";
import { fetchProducts, fetchPanels } from "src/api/snappshop";
/* -------------------------------------------------------------------------- */
import "ag-grid-community/styles/ag-grid.css"; // Mandatory CSS required by the grid
import "ag-grid-community/styles/ag-theme-quartz.css"; // Optional Theme applied to the grid
import axios from "axios";
import AuthContext from "src/context/auth/AuthContext";
import LogoRenderer from "src/components/AgTable/LogoRenderer";
/* -------------------------------------------------------------------------- */

interface CustomTableProps extends AgGridReactProps {
	// Add any additional props specific to your custom table component
}
const gridOptions = {
    rowHeight: 50,

    // other grid options ...
}
const columns = [
	{
		field: "product_data.thumbnail",
		headerName: "",
		cellRenderer: LogoRenderer,
		cellClass: "logoCell",
		
	},

	{
		field: "pid",
		headerName: "شناسه",
		
	},
	
	{
		field: "product_data.product_number",
		headerName: "کد محصول",
		
	},

	{
		field: "product_data.title",
		headerName: "نام",
	},
	{
		field: "min_price",
		headerName: "کمترین قیمت",
		editable: true,
		cellEditor: "agNumberCellEditor",
		cellEditorParams: {
			min: 0,
		},
	},

	{
		field: "max_price",
		headerName: "بیشترین قیمت",
		editable: true,
		cellEditor: "agNumberCellEditor",
		cellEditorParams: {
			min: 0,
		},
	},
];

const GridExample: React.FC<CustomTableProps> = () => {
	const pagination = true;

	// const panel_id = "demo-panel"

	const theme = useTheme();
	const tableTheme =
		theme.palette.mode == "dark" ? "ag-theme-quartz-dark" : "ag-theme-quartz";

	const { isLoading, isError, data, error } = useQuery(
		["data"],
		() => fetchProducts(),
		{
			retry: 1,
			cacheTime: 0,
		}
	);

	if (isLoading) {
		return <div>Loading...</div>;
	}

	if (isError) {
		if (error instanceof Error) {
			console.log("error");
			return <div>Error: {error.message}</div>;
		}
	}

	console.log(isLoading, isError, data);
	return (
		// wrapping container with theme & size

		<div
			className={tableTheme} // applying the grid theme
			style={{ height: 500 }} // the grid will fill the size of the parent container
		>
			<AgGridReact
				rowHeight={60} 
				pagination={pagination}
				enableRtl={true}
				rowData={data.rows}
				columnDefs={columns}
				enableCellTextSelection = {true}
			/>
		</div>
	);
};

const SnappTable = GridExample;
export default SnappTable;
