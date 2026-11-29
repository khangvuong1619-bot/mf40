//+------------------------------------------------------------------+
//| XAU01_Demo.mq5  -  EA CHI DEMO, khop luat voi src/backtest_csv.py |
//| Luat: nen D1 DA DONG: close > SMA(n) -> giu mua, nguoc lai thoat. |
//|       SL = AtrMult * ATR(AtrN) tai nen tin hieu. Lot lam tron XUONG.
//| CHUA BIEN DICH/CHAY THU tren MT5 thuc (viet o moi truong Linux).  |
//| Khong phai loi khuyen dau tu. Hay chay Strategy Tester truoc.     |
//+------------------------------------------------------------------+
#property strict
#property version "0.10"
#include <Trade\Trade.mqh>

input double RiskPct      = 1.0;      // rui ro moi lenh (% von)  -- khop config/nguong.json
input int    SmaN         = 200;      // SMA tren nen D1
input int    AtrN         = 20;       // ATR tren nen D1
input double AtrMult      = 3.0;      // SL = AtrMult * ATR
input double DailyLossPct = 2.0;      // kill switch: lo ngay >= x% von dau ngay -> khoa lenh moi
input int    MaxSpreadPts = 0;        // 0 = khong loc; >0: bo qua vao lenh neu spread (points) lon hon
input long   MagicNumber  = 40010001; // tach lenh cua EA khoi lenh tay
input string StopFile     = "STOP";   // tao file ten nay (khop config/nguong.json) trong Common\Files -> EA ngung mo lenh moi

CTrade trade;
int    hSma = INVALID_HANDLE, hAtr = INVALID_HANDLE;
datetime lastBar = 0;
int    dayKey = -1;
double dayStartEquity = 0.0;
bool   khoaHomNay = false;   // da cham tran lo ngay -> khoa lenh MOI het ngay (SL cua lenh dang co giu nguyen)

//--- Chot an toan 1: chi chay tren tai khoan DEMO, khung D1 (fail-closed)
int OnInit()
  {
   if(AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO)
     {
      Print("XAU01: KHONG phai tai khoan DEMO -> tu choi chay.");
      return INIT_FAILED;
     }
   if(Period() != PERIOD_D1)
     {
      Print("XAU01: chi chay tren khung D1.");
      return INIT_FAILED;
     }
   if(RiskPct <= 0.0 || RiskPct > 1.0)          // luat cung: toi da 1% moi lenh (AGENTS.md)
     {
      Print("XAU01: RiskPct phai trong (0; 1.0] -> tu choi chay.");
      return INIT_FAILED;
     }
   hSma = iMA(_Symbol, PERIOD_D1, SmaN, 0, MODE_SMA, PRICE_CLOSE);
   hAtr = iATR(_Symbol, PERIOD_D1, AtrN);
   if(hSma == INVALID_HANDLE || hAtr == INVALID_HANDLE)
     {
      Print("XAU01: khong tao duoc indicator.");
      return INIT_FAILED;
     }
   trade.SetExpertMagicNumber(MagicNumber);
   lastBar = iTime(_Symbol, PERIOD_D1, 0);      // khoi dong giua phien: CHO nen D1 moi, khong vao lenh ngay
   Print("XAU01: khoi dong tren DEMO, ", _Symbol, ", risk ", RiskPct, "%");
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason)
  {
   if(hSma != INVALID_HANDLE) IndicatorRelease(hSma);
   if(hAtr != INVALID_HANDLE) IndicatorRelease(hAtr);
  }

//--- Lot theo thong so broker, lam tron XUONG; duoi volume_min -> 0 (khong vao lenh)
double LotTheoRuiRo(const double riskMoney, const double slDist)
  {
   double tickSize = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   double tickVal  = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE_LOSS);
   if(tickVal <= 0.0) tickVal = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   if(tickSize <= 0.0 || tickVal <= 0.0 || step <= 0.0 || slDist <= 0.0 || riskMoney <= 0.0)
      return 0.0;                                   // thieu thong so -> khong vao lenh
   double lossPerLot = slDist / tickSize * tickVal;
   double raw = riskMoney / lossPerLot;
   double lot = MathFloor(raw / step + 1e-9) * step;
   if(lot < vmin) return 0.0;                       // KHONG lam tron len
   return NormalizeDouble(MathMin(lot, vmax), 8);
  }

bool CoViThe(ulong &ticket)
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(t == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) == _Symbol &&
         PositionGetInteger(POSITION_MAGIC) == MagicNumber)
        { ticket = t; return true; }
     }
   return false;
  }

//--- Chot an toan 2: kill switch. Kiem MOI TICK (khong chi luc vao lenh).
//    Von dau ngay = equity o tick dau tien cua ngay may chu. Cham tran -> khoa lenh MOI het ngay; SL cu giu nguyen.
void CapNhatKhoa()
  {
   MqlDateTime d; TimeToStruct(TimeCurrent(), d);
   int key = d.year * 1000 + d.day_of_year;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   if(key != dayKey) { dayKey = key; dayStartEquity = eq; khoaHomNay = false; }
   if(khoaHomNay) return;
   if(dayStartEquity <= 0.0 || eq <= 0.0) { khoaHomNay = true; return; }   // so la -> dung (fail-closed)
   double loPct = (dayStartEquity - eq) / dayStartEquity * 100.0;
   if(loPct >= DailyLossPct)
     {
      khoaHomNay = true;
      PrintFormat("XAU01: KILL SWITCH - lo ngay %.2f%% >= %.2f%% -> khoa lenh moi het ngay.", loPct, DailyLossPct);
     }
  }

bool DangBiKhoa()
  {
   return khoaHomNay || FileIsExist(StopFile, FILE_COMMON);
  }

void OnTick()
  {
   CapNhatKhoa();
   datetime bar0 = iTime(_Symbol, PERIOD_D1, 0);
   if(bar0 == 0 || bar0 == lastBar) return;   // chi xu ly 1 lan khi nen D1 moi mo (tin hieu tu nen DA DONG)
   lastBar = bar0;

   double sma[1], atr[1];
   if(CopyBuffer(hSma, 0, 1, 1, sma) != 1 || CopyBuffer(hAtr, 0, 1, 1, atr) != 1) return;
   double close1 = iClose(_Symbol, PERIOD_D1, 1);
   if(close1 <= 0.0 || sma[0] <= 0.0 || atr[0] <= 0.0) return;
   bool muonGiu = (close1 > sma[0]);

   ulong ticket;
   if(CoViThe(ticket))
     {
      if(!muonGiu && !trade.PositionClose(ticket))
         PrintFormat("XAU01: dong lenh that bai, retcode=%d", trade.ResultRetcode());
      return;
     }
   if(!muonGiu) return;
   if(DangBiKhoa()) { Print("XAU01: dang bi khoa (kill switch / STOP) -> khong vao lenh."); return; }

   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   if(MaxSpreadPts > 0 && SymbolInfoInteger(_Symbol, SYMBOL_SPREAD) > MaxSpreadPts) return;
   double slDist = AtrMult * atr[0];
   double sl = NormalizeDouble(ask - slDist, _Digits);
   if(sl <= 0.0) { Print("XAU01: SL <= 0 -> bo qua."); return; }   // moi lenh phai co SL hop le
   double stopsLvl = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) * _Point;
   if(ask - sl < stopsLvl) { Print("XAU01: SL qua gan (stops level) -> bo qua."); return; }

   double riskMoney = AccountInfoDouble(ACCOUNT_EQUITY) * RiskPct / 100.0;
   double lot = LotTheoRuiRo(riskMoney, ask - sl);
   if(lot <= 0.0) { Print("XAU01: lot < volume_min -> KHONG vao lenh."); return; }

   if(!trade.Buy(lot, _Symbol, ask, sl, 0.0, "XAU01"))
      PrintFormat("XAU01: vao lenh that bai, retcode=%d (%s)", trade.ResultRetcode(), trade.ResultRetcodeDescription());
   else
      PrintFormat("XAU01: BUY %.2f lot, SL %.2f, risk %.2f", lot, sl, riskMoney);
  }
