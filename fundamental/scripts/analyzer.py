import json
import os
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(filename='logs/analysis.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

def load_criteria():
    with open('criteria.json', 'r') as f:
        return json.load(f)

def analyze_fundamental(ticker, data, debt_maturity_risk="low", expansion_score=3):
    criteria = load_criteria()
    report = []
    
    # 1. Debt-to-Equity
    debt_to_equity = data.get('debtToEquity', 0) / 100
    if debt_to_equity > criteria['max_debt_to_equity']:
        report.append(f"WARNING: {ticker} Debt-to-Equity ({debt_to_equity:.2f}) > {criteria['max_debt_to_equity']}")
    else:
        report.append(f"OK: {ticker} Debt-to-Equity ({debt_to_equity:.2f}) sehat.")

    # 2. Current Ratio
    current_ratio = data.get('currentRatio', 0)
    if current_ratio < criteria['min_current_ratio']:
        report.append(f"WARNING: {ticker} Current Ratio ({current_ratio:.2f}) < {criteria['min_current_ratio']}")
    else:
        report.append(f"OK: {ticker} Current Ratio ({current_ratio:.2f}) sehat.")

    # 3. ROE
    roe = data.get('returnOnEquity', 0)
    if roe < criteria['min_roe']:
        report.append(f"WARNING: {ticker} ROE ({roe:.2%}) < {criteria['min_roe']:.0%}")
    else:
        report.append(f"OK: {ticker} ROE ({roe:.2%}) sehat.")

    # 4. Debt Maturity Risk
    risk_map = {"low": 1, "medium": 2, "high": 3}
    if risk_map.get(debt_maturity_risk, 0) > risk_map.get(criteria['max_debt_maturity_risk'], 2):
        report.append(f"WARNING: {ticker} Debt Maturity Risk ({debt_maturity_risk}) terlalu tinggi.")
    else:
        report.append(f"OK: {ticker} Debt Maturity Risk ({debt_maturity_risk}) aman.")

    # 5. Expansion Strategy Score
    if expansion_score < criteria['min_expansion_strategy_score']:
        report.append(f"WARNING: {ticker} Expansion Score ({expansion_score}) < {criteria['min_expansion_strategy_score']}")
    else:
        report.append(f"OK: {ticker} Expansion Score ({expansion_score}) baik.")

    # 6. CapEx to Revenue (Oracle-style risk)
    capex = data.get('capitalExpenditures', 0)
    revenue = data.get('totalRevenue', 1)
    capex_to_rev = capex / revenue
    if capex_to_rev > criteria['max_capex_to_revenue']:
        report.append(f"WARNING: {ticker} CapEx-to-Revenue ({capex_to_rev:.2f}) > {criteria['max_capex_to_revenue']}")
    else:
        report.append(f"OK: {ticker} CapEx-to-Revenue ({capex_to_rev:.2f}) sehat.")

    # 7. Net Debt to EBITDA (Oracle-style risk)
    net_debt = data.get('totalDebt', 0) - data.get('totalCash', 0)
    ebitda = data.get('ebitda', 1)
    net_debt_to_ebitda = net_debt / ebitda
    if net_debt_to_ebitda > criteria['max_net_debt_to_ebitda']:
        report.append(f"WARNING: {ticker} Net Debt-to-EBITDA ({net_debt_to_ebitda:.2f}) > {criteria['max_net_debt_to_ebitda']}")
    else:
        report.append(f"OK: {ticker} Net Debt-to-EBITDA ({net_debt_to_ebitda:.2f}) sehat.")

    # 8. FCF Conversion (Oracle-style risk)
    fcf = data.get('freeCashflow', 0)
    net_income = data.get('netIncomeToCommon', 1)
    fcf_conv = fcf / net_income
    if fcf_conv < criteria['min_fcf_conversion']:
        report.append(f"WARNING: {ticker} FCF Conversion ({fcf_conv:.2f}) < {criteria['min_fcf_conversion']}")
    else:
        report.append(f"OK: {ticker} FCF Conversion ({fcf_conv:.2f}) sehat.")

    # 9. Forward P/E (Valuation)
    forward_pe = data.get('forwardPE', 0)
    if forward_pe > criteria['max_forward_pe']:
        report.append(f"WARNING: {ticker} Forward P/E ({forward_pe:.2f}) > {criteria['max_forward_pe']}")
    else:
        report.append(f"OK: {ticker} Forward P/E ({forward_pe:.2f}) sehat.")

    # 10. Price to Cash Flow (Valuation)
    price_to_cf = data.get('priceToCashFlow', 0)
    if price_to_cf > criteria['max_price_to_cash_flow']:
        report.append(f"WARNING: {ticker} Price-to-Cash Flow ({price_to_cf:.2f}) > {criteria['max_price_to_cash_flow']}")
    else:
        report.append(f"OK: {ticker} Price-to-Cash Flow ({price_to_cf:.2f}) sehat.")

    # 11. EV to EBITDA (Valuation)
    ev_to_ebitda = data.get('enterpriseToEbitda', 0)
    if ev_to_ebitda > criteria['max_ev_to_ebitda']:
        report.append(f"WARNING: {ticker} EV/EBITDA ({ev_to_ebitda:.2f}) > {criteria['max_ev_to_ebitda']}")
    else:
        report.append(f"OK: {ticker} EV/EBITDA ({ev_to_ebitda:.2f}) sehat.")

    # 12. ROIC (Profitability)
    roic = data.get('returnOnInvestedCapital', 0)
    if roic < criteria['min_roic']:
        report.append(f"WARNING: {ticker} ROIC ({roic:.2%}) < {criteria['min_roic']:.0%}")
    else:
        report.append(f"OK: {ticker} ROIC ({roic:.2%}) sehat.")

    # 14. Quick Ratio (Liquidity)
    quick_ratio = data.get('quickRatio', 0)
    if quick_ratio < criteria['min_quick_ratio']:
        report.append(f"WARNING: {ticker} Quick Ratio ({quick_ratio:.2f}) < {criteria['min_quick_ratio']}")
    else:
        report.append(f"OK: {ticker} Quick Ratio ({quick_ratio:.2f}) sehat.")

    # 15. Inventory Turnover (Efficiency)
    inv_turnover = data.get('inventoryTurnover', 0)
    if inv_turnover < criteria['min_inventory_turnover']:
        report.append(f"WARNING: {ticker} Inventory Turnover ({inv_turnover:.2f}) < {criteria['min_inventory_turnover']}")
    else:
        report.append(f"OK: {ticker} Inventory Turnover ({inv_turnover:.2f}) sehat.")

    # 17. FCF per Share Growth (Growth)
    fcf_per_share = data.get('freeCashflow', 0) / data.get('sharesOutstanding', 1)
    # Note: In a real scenario, we would compare this with previous year's data
    # For now, we check if it's positive as a baseline
    if fcf_per_share <= 0:
        report.append(f"WARNING: {ticker} FCF per Share is non-positive.")
    else:
        report.append(f"OK: {ticker} FCF per Share is positive.")

    # 18. Book Value per Share Growth (Growth)
    bv_per_share = data.get('bookValue', 0)
    if bv_per_share <= 0:
        report.append(f"WARNING: {ticker} Book Value per Share is non-positive.")
    else:
        report.append(f"OK: {ticker} Book Value per Share is positive.")

    # 20. Earnings Surprise (Growth/Sentiment)
    # Note: yfinance doesn't provide direct 'surprise' history, 
    # but we can check if current EPS is meeting estimates
    eps_actual = data.get('trailingEps', 0)
    eps_estimate = data.get('forwardEps', 0)
    
    if eps_estimate > 0:
        surprise = (eps_actual - eps_estimate) / eps_estimate
        if surprise < criteria['min_earnings_surprise_threshold']:
            report.append(f"WARNING: {ticker} Earnings Surprise ({surprise:.2%}) < {criteria['min_earnings_surprise_threshold']:.0%}")
        else:
            report.append(f"OK: {ticker} Earnings Surprise ({surprise:.2%}) sehat.")
    else:
        report.append(f"INFO: {ticker} Estimasi EPS tidak tersedia.")

    for line in report:
        logging.info(line)
        
    return report
