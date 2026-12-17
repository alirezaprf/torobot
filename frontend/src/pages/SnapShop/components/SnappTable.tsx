import React, { useMemo, useRef } from "react";
import { AgGridReact } from "ag-grid-react";
import { ColDef } from "ag-grid-community";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { fetchProducts, updateProduct, Product } from "src/api/snappshop";
import LogoRenderer from "src/components/AgTable/LogoRenderer";
import { enqueueSnackbar, SnackbarProvider } from "notistack";
import { isAxiosError } from "axios";

import "ag-grid-community/styles/ag-grid.css";
import "ag-grid-community/styles/ag-theme-quartz.css";

const SnappTable = ({ fa, search }: { fa: boolean; search: string }) => {
	const client = useQueryClient();
	const saving = useRef(false);
	const { isLoading, isError, data, refetch } = useQuery(
		["data"], fetchProducts, { retry: 1, refetchOnWindowFocus: false }
	);

	const columns = useMemo<ColDef<Product>[]>(() => {
		const price: ColDef<Product> = {
			editable: () => !saving.current,
			cellEditor: "agNumberCellEditor",
			cellEditorParams: { min: 0, precision: 0 },
			cellClass: "price",
			headerClass: "priceHeading",
			minWidth: 150,
			flex: 1,
			valueFormatter: p => p.value?.toLocaleString(fa ? "fa-IR" : "en-US"),
		};
		return [
			{
				field: "product_data.thumbnail",
				headerName: "",
				cellRenderer: LogoRenderer,
				cellClass: "logoCell",
				width: 64,
				sortable: false,
				resizable: false,
			},
			{
				field: fa ? "product_data.title_fa" : "product_data.title",
				headerName: fa ? "نام" : "Product",
				minWidth: 238, flex: 1.8, cellClass: "title",
			},
			{
				field: "pid",
				headerName: fa ? "شناسه" : "ID",
				width: 96, cellClass: "code",
			},
			{
				field: "product_data.product_number",
				headerName: fa ? "کد محصول" : "Product code",
				width: 148, cellClass: "code",
			},
			{
				...price, field: "min_price",
				headerName: fa ? "کمترین قیمت" : "Min price",
			},
			{
				...price, field: "max_price",
				headerName: fa ? "بیشترین قیمت" : "Max price",
			},
		];
	}, [fa]);

	if (isLoading) return <div>{fa ? "در حال بارگیری…" : "Loading…"}</div>;
	if (isError || !data) return <button onClick={() => refetch()}>{fa ? "تلاش مجدد" : "Reload catalogue"}</button>;

	return (
		<div className="ag-theme-quartz">
			<SnackbarProvider maxSnack={1} autoHideDuration={2600} />
			<AgGridReact<Product>
				rowHeight={60}
				pagination={true}
				paginationPageSize={6}
				paginationPageSizeSelector={false}
				enableRtl={fa}
				localeText={fa ? {
					page: "صفحه", to: "تا", of: "از", nextPage: "صفحه بعد",
					lastPage: "صفحه آخر", previousPage: "صفحه قبل",
					firstPage: "صفحه اول", noRowsToShow: "محصولی یافت نشد",
				} : undefined}
				quickFilterText={search}
				rowData={data.rows}
				columnDefs={columns}
				getRowId={e => e.data.pid}
				enableCellTextSelection={true}
				readOnlyEdit={true}
				onCellEditRequest={async (e) => {
					if (saving.current || !e.colDef.field || e.newValue === e.oldValue) return;
					saving.current = true;
					try {
						await updateProduct(e.data.panel_id, e.data.pid, e.colDef.field, e.newValue);
						await client.invalidateQueries(["data"]);
						enqueueSnackbar(fa ? "تغییر یافت." : "Price saved", { variant: "success" });
					} catch (error) {
						const invalid = isAxiosError(error) && error.response?.status === 422;
						enqueueSnackbar(invalid
							? (fa ? "محدوده قیمت نامعتبر است" : "Invalid price range. Check both prices.")
							: (fa ? "ذخیره تأیید نشد" : "Save unconfirmed. Reload to check."),
							{ variant: invalid ? "warning" : "error" });
					} finally {
						saving.current = false;
					}
				}}
			/>
		</div>
	);
};

export default SnappTable;
