import React, { useState } from "react";
import { useTheme } from "@mui/material";
import { AgGridReact, AgGridReactProps } from "ag-grid-react"; // React Data Grid Component
import { useQuery } from "react-query";
import { ColDef } from "ag-grid-community";

/* -------------------------------------------------------------------------- */
import "ag-grid-community/styles/ag-grid.css"; // Mandatory CSS required by the grid
import "ag-grid-community/styles/ag-theme-quartz.css"; // Optional Theme applied to the grid
import axios from "axios";
/* -------------------------------------------------------------------------- */

interface CustomTableProps extends AgGridReactProps {
	// Add any additional props specific to your custom table component
}

const fetchData = async () => {
	try {
		console.log("request");
		const response = await axios.get("example.invalid");
		const data = response.data.products;
		return {
			cols: Object.keys(data[0]),
			rows: data,
		};
	} catch (error) {
		throw error;
	}
};

const GridExample: React.FC<CustomTableProps> = () => {
	// Row Data: The data to be displayed.
	const [rowData, setRowData] = useState([
		{
			make: "تسلا",
			model: "Model Y",
			price: 64950,
			electric: true,
			year: 2023,
			color: "Red",
			inStock: true,
			mileage: 0,
		},
		{
			make: "فورد",
			model: "F-Series",
			price: 33850,
			electric: false,
			year: 2022,
			color: "Blue",
			inStock: false,
			mileage: 15000,
		},
		{
			make: "Toyota",
			model: "Corolla",
			price: 29600,
			electric: false,
			year: 2024,
			color: "White",
			inStock: true,
			mileage: 5000,
		},
		{
			make: "Chevrolet",
			model: "Silverado",
			price: 39900,
			electric: false,
			year: 2023,
			color: "Black",
			inStock: true,
			mileage: 10000,
		},
		{
			make: "Honda",
			model: "Civic",
			price: 21700,
			electric: false,
			year: 2022,
			color: "Silver",
			inStock: false,
			mileage: 20000,
		},
		{
			make: "Nissan",
			model: "Altima",
			price: 24850,
			electric: false,
			year: 2024,
			color: "Gray",
			inStock: true,
			mileage: 8000,
		},
		{
			make: "BMW",
			model: "3 Series",
			price: 41650,
			electric: false,
			year: 2023,
			color: "Green",
			inStock: true,
			mileage: 6000,
		},
		{
			make: "Audi",
			model: "A4",
			price: 39900,
			electric: false,
			year: 2022,
			color: "Yellow",
			inStock: false,
			mileage: 25000,
		},
		{
			make: "Mercedes-Benz",
			model: "C-Class",
			price: 41950,
			electric: false,
			year: 2023,
			color: "Orange",
			inStock: true,
			mileage: 7000,
		},
		{
			make: "Volkswagen",
			model: "Jetta",
			price: 20095,
			electric: false,
			year: 2024,
			color: "Purple",
			inStock: true,
			mileage: 4000,
		},
	]);

	// Column Definitions: Defines the columns to be displayed.
	const [colDefs, setColDefs] = useState<ColDef[]>([
		{ field: "make" },
		{ field: "model" },
		{ field: "price" },
		{ field: "electric" },
		{ field: "year" },
		{ field: "color" },
		{ field: "inStock" },
		{ field: "mileage" },
	]);

	// ...
	const pagination = true;

	const theme = useTheme();
	const tableTheme =
		theme.palette.mode == "dark" ? "ag-theme-quartz-dark" : "ag-theme-quartz";

	const { isLoading, isError, data, error } = useQuery("data", fetchData, {
		retry: 1,
		cacheTime: 0,
	});

	if (isLoading) {
		return <div>Loading...</div>;
	}

	if (isError) {
		if (error instanceof Error) {
			console.log("error");
			return <div>Error: {error.message}</div>;
		}
	}

	

	

	console.log(isLoading , isError);
	return (
		// wrapping container with theme & size

		<div
			className={tableTheme} // applying the grid theme
			style={{ height: 500 }} // the grid will fill the size of the parent container
		>
			<AgGridReact
				pagination={pagination}
				enableRtl={true}
				rowData={rowData}
				columnDefs={
					data.cols.map((i) => { field: i })
				}
			/>
		</div>
	);
};

const SnappTable = GridExample;
export default SnappTable;
