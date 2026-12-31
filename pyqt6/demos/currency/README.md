# Doughnut — An exchange rate tracker for people nuts about dough, in PyQt.

This is a simple currency exchange rate tracker implemented in PyQt, using European Central Bank reference
rates from the [AllRatesToday](https://allratestoday.com) API. The default setup shows currency data for the preceding
180 days.

![Doughnut](screenshot-currency1.jpg)

Currency rates for a given date are shown in the right hand panel and updated to follow the position of the mouse.

![Doughnut](screenshot-currency2.jpg)

> If you want to learn more about build GUI applications with Python,
take a look at my [PyQt5 tutorials](https://www.pythonguis.com)
which covers everything you need to know to start building your own applications with PyQt5.

## Code notes

### Data handling

The interface presents a tracking plot (using PyQtGraph) of rates over the past 180 days. All days are loaded with a
single request, so we don't spam a free service. There are no rates for weekends and holidays, so the last available
rate is used for those days.

### Conversions

By default the app retrieves EUR rates and shows conversions to this base currency. If you change base currency
it will retrieve all data again for that new currency. This is daft, since if we have rates vs. EUR we can calculate
any other currency->currency conversion via EUR (with a small loss of accuracy).


