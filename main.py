import os
import pysnowball as ball
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier
from dotenv import load_dotenv
from typing import Optional

load_dotenv()
XUEQIU_TOKEN = os.getenv("XUEQIU_TOKEN")
MCP_API_KEY = os.getenv("MCP_API_KEY", "your-secret-api-key")

ball.set_token(XUEQIU_TOKEN)

# Authentication - Static API Key
auth_verifier = StaticTokenVerifier(
    tokens={
        MCP_API_KEY: {
            "client_id": "authorized_client",
            "scopes": ["read:data", "write:data"]
        }
    }
)

mcp = FastMCP(name="Xueqiu Mcp", debug=True, auth=auth_verifier)

# ==================== Quote APIs ====================

@mcp.tool()
def quote(symbol: str) -> dict:
    """Get stock quote from Xueqiu."""
    result = ball.quotec(symbol)
    return result

@mcp.tool()
def quote_current(symbol: str) -> dict:
    """Get current quote for a symbol."""
    return ball.quote_current(symbol)

@mcp.tool()
def quote_detail(symbol: str) -> dict:
    """Get detailed quote for a symbol."""
    return ball.quote_detail(symbol)

@mcp.tool()
def pankou(symbol: str) -> dict:
    """Get pankou (order book) data for a symbol."""
    return ball.pankou(symbol)

@mcp.tool()
def suggest_stock(keyword: str) -> dict:
    """Search and suggest stocks based on keyword."""
    return ball.suggest_stock(keyword)

# ==================== Financial Statement APIs ====================

@mcp.tool()
def balance(symbol: str, is_annals: int = 0, count: int = 10) -> dict:
    """Get balance sheet for a symbol."""
    return ball.balance(symbol, is_annals, count)

@mcp.tool()
def balance_v2(symbol: str, count: int = 10, region: str = 'cn', report_type: str = 'all', is_detail: bool = True) -> dict:
    """Get balance sheet (v2) for a symbol."""
    return ball.balance_v2(symbol, count, region, report_type, is_detail)

@mcp.tool()
def income(symbol: str, is_annals: int = 0, count: int = 10) -> dict:
    """Get income statement for a symbol."""
    return ball.income(symbol, is_annals, count)

@mcp.tool()
def income_v2(symbol: str, count: int = 10, region: str = 'cn', report_type: str = 'all', is_detail: bool = True) -> dict:
    """Get income statement (v2) for a symbol."""
    return ball.income_v2(symbol, count, region, report_type, is_detail)

@mcp.tool()
def cash_flow(symbol: str, is_annals: int = 0, count: int = 10) -> dict:
    """Get cash flow statement for a symbol."""
    return ball.cash_flow(symbol, is_annals, count)

@mcp.tool()
def cash_flow_v2(symbol: str, count: int = 10, region: str = 'cn', report_type: str = 'all', is_detail: bool = True) -> dict:
    """Get cash flow statement (v2) for a symbol."""
    return ball.cash_flow_v2(symbol, count, region, report_type, is_detail)

# ==================== Indicator APIs ====================

@mcp.tool()
def indicator(symbol: str, is_annals: int = 0, count: int = 10) -> dict:
    """Get financial indicators for a symbol."""
    return ball.indicator(symbol, is_annals, count)

@mcp.tool()
def indicator_v2(symbol: str, count: int = 10, region: str = 'cn', report_type: str = 'all', is_detail: bool = True) -> dict:
    """Get financial indicators (v2) for a symbol."""
    return ball.indicator_v2(symbol, count, region, report_type, is_detail)

@mcp.tool()
def main_indicator(symbol: str) -> dict:
    """Get main financial indicators for a symbol."""
    return ball.main_indicator(symbol)

# ==================== Business Analysis APIs ====================

@mcp.tool()
def business(symbol: str, is_annals: int = 0, count: int = 10) -> dict:
    """Get business data for a symbol."""
    return ball.business(symbol, is_annals, count)

@mcp.tool()
def business_analysis(symbol: str) -> dict:
    """Get business analysis for a symbol."""
    return ball.business_analysis(symbol)

# ==================== Shareholder APIs ====================

@mcp.tool()
def holders(symbol: str) -> dict:
    """Get shareholder information for a symbol."""
    return ball.holders(symbol)

@mcp.tool()
def top_holders(symbol: str, circula: int = 1) -> dict:
    """Get top holders for a symbol."""
    return ball.top_holders(symbol, circula)

@mcp.tool()
def skholder(symbol: str) -> dict:
    """Get shareholder data for a symbol."""
    return ball.skholder(symbol)

@mcp.tool()
def skholderchg(symbol: str) -> dict:
    """Get shareholder change data for a symbol."""
    return ball.skholderchg(symbol)

@mcp.tool()
def org_holding_change(symbol: str) -> dict:
    """Get organization holding change data for a symbol."""
    return ball.org_holding_change(symbol)

@mcp.tool()
def shareschg(symbol: str, count: int = 5) -> dict:
    """Get share change data for a symbol."""
    return ball.shareschg(symbol, count)

# ==================== Capital Flow APIs ====================

@mcp.tool()
def capital_flow(symbol: str) -> dict:
    """Get capital flow data for a symbol."""
    return ball.capital_flow(symbol)

@mcp.tool()
def capital_history(symbol: str, count: int = 20) -> dict:
    """Get capital flow history for a symbol."""
    return ball.capital_history(symbol, count)

@mcp.tool()
def capital_assort(symbol: str) -> dict:
    """Get capital assort data for a symbol."""
    return ball.capital_assort(symbol)

# ==================== Industry APIs ====================

@mcp.tool()
def industry(symbol: str) -> dict:
    """Get industry information for a symbol."""
    return ball.industry(symbol)

@mcp.tool()
def industry_compare(symbol: str) -> dict:
    """Get industry comparison data for a symbol."""
    return ball.industry_compare(symbol)

# ==================== K-Line APIs ====================

@mcp.tool()
def kline(symbol: str, period: str = 'day', count: int = 284) -> dict:
    """Get K-line data for a symbol. Period can be: day, week, month, quarter, year, 1m, 5m, 15m, 30m, 60m, 120m."""
    return ball.kline(symbol, period, count)

# ==================== Trading APIs ====================

@mcp.tool()
def blocktrans(symbol: str, page: int = 1, size: int = 30) -> dict:
    """Get block transaction data for a symbol."""
    return ball.blocktrans(symbol, page, size)

@mcp.tool()
def margin(symbol: str, page: int = 1, size: int = 180) -> dict:
    """Get margin trading data for a symbol."""
    return ball.margin(symbol, page, size)

# ==================== Corporate Actions APIs ====================

@mcp.tool()
def bonus(symbol: str, page: int = 1, size: int = 10) -> dict:
    """Get bonus/dividend data for a symbol."""
    return ball.bonus(symbol, page, size)

@mcp.tool()
def report(symbol: str) -> dict:
    """Get report data for a symbol."""
    return ball.report(symbol)

@mcp.tool()
def earningforecast(symbol: str) -> dict:
    """Get earning forecast data for a symbol."""
    return ball.earningforecast(symbol)

# ==================== Index APIs ====================

@mcp.tool()
def index_basic_info(symbols: str) -> dict:
    """Get basic information for index symbols."""
    return ball.index_basic_info(symbols)

@mcp.tool()
def index_details_data(symbols: str) -> dict:
    """Get detailed data for index symbols."""
    return ball.index_details_data(symbols)

@mcp.tool()
def index_perf_7(symbols: str) -> dict:
    """Get 7-day performance for index symbols."""
    return ball.index_perf_7(symbols)

@mcp.tool()
def index_perf_30(symbols: str) -> dict:
    """Get 30-day performance for index symbols."""
    return ball.index_perf_30(symbols)

@mcp.tool()
def index_perf_90(symbols: str) -> dict:
    """Get 90-day performance for index symbols."""
    return ball.index_perf_90(symbols)

@mcp.tool()
def index_weight_top10(symbols: str) -> dict:
    """Get top 10 weighted stocks for index symbols."""
    return ball.index_weight_top10(symbols)

# ==================== Fund APIs ====================

@mcp.tool()
def fund_info(fund_code: str) -> dict:
    """Get fund information."""
    return ball.fund_info(fund_code)

@mcp.tool()
def fund_detail(fund_code: str) -> dict:
    """Get fund details."""
    return ball.fund_detail(fund_code)

@mcp.tool()
def fund_achievement(fund_code: str) -> dict:
    """Get fund achievement data."""
    return ball.fund_achievement(fund_code)

@mcp.tool()
def fund_asset(fund_code: str) -> dict:
    """Get fund asset allocation data."""
    return ball.fund_asset(fund_code)

@mcp.tool()
def fund_derived(fund_code: str) -> dict:
    """Get fund derived data."""
    return ball.fund_derived(fund_code)

@mcp.tool()
def fund_growth(fund_code: str, day: str = 'ty') -> dict:
    """Get fund growth data. Day can be: ty (this year), ly (last year), etc."""
    return ball.fund_growth(fund_code, day)

@mcp.tool()
def fund_manager(fund_code: str, post_status: int = 1) -> dict:
    """Get fund manager information."""
    return ball.fund_manager(fund_code, post_status)

@mcp.tool()
def fund_nav_history(fund_code: str, page: int = 1, size: int = 10) -> dict:
    """Get fund NAV history."""
    return ball.fund_nav_history(fund_code, page, size)

@mcp.tool()
def fund_trade_date(fund_code: str) -> dict:
    """Get fund trade date information."""
    return ball.fund_trade_date(fund_code)

@mcp.tool()
def nav_daily(symbol: str) -> dict:
    """Get daily NAV for a symbol."""
    return ball.nav_daily(symbol)

# ==================== Convertible Bond APIs ====================

@mcp.tool()
def convertible_bond(page_size: int, page_count: int) -> dict:
    """Get convertible bond data."""
    return ball.convertible_bond(page_size, page_count)

# ==================== Northbound APIs ====================

@mcp.tool()
def northbound_shareholding_sh(txt_date: Optional[str] = None) -> dict:
    """Get Shanghai northbound shareholding data. Date format: '%Y/%m/%d'"""
    return ball.northbound_shareholding_sh(txt_date)

@mcp.tool()
def northbound_shareholding_sz(txt_date: Optional[str] = None) -> dict:
    """Get Shenzhen northbound shareholding data. Date format: '%Y/%m/%d'"""
    return ball.northbound_shareholding_sz(txt_date)

# ==================== Portfolio/Watchlist APIs ====================

@mcp.tool()
def watch_list() -> dict:
    """Get user's watch list."""
    return ball.watch_list()

@mcp.tool()
def watch_stock(stock_id: str) -> dict:
    """Get detailed information for a stock in watch list."""
    return ball.watch_stock(stock_id)

@mcp.tool()
def rebalancing_current(symbol: str) -> dict:
    """Get current rebalancing data for a portfolio."""
    return ball.rebalancing_current(symbol)

@mcp.tool()
def rebalancing_history(symbol: str, count: int = 20, page: int = 1) -> dict:
    """Get rebalancing history for a portfolio."""
    return ball.rebalancing_history(symbol, count, page)


if __name__ == "__main__":
    # Use HTTP transport to enable authentication
    # Listening on http://0.0.0.0:8000/mcp
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)