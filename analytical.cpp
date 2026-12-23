#include "analytical.hpp"
#include <cmath>
#include <stdexcept>

double goldstein(double eta, double tau, int n)
{
    if (tau < 0.0) return 0.0;
    if (n <= 0 || n % 2 != 0) throw std::invalid_argument("Invalid number of intervals");

    const double h = eta / n;
    auto f = [tau](double l)
        {
            return std::exp(-l) * std::cyl_bessel_i(0.0, 2.0 * std::sqrt(l * tau));
        };

    double sum = f(0.0) + f(eta);

    for (int i = 1; i < n; ++i)
    {
        const double l = i * h;

        if (i % 2 == 0) sum += 2.0 * f(l);
        else sum += 4.0 * f(l);
    }

    const double integral = h * sum / 3.0;
    return 1.0 - std::exp(-tau) * integral;
}

double analytical_concentration
(
    double x, double t, double C0,
    double u, double phi, double R,
    double k1, double k2)
{
    const double eta = k1 * x / u;
    const double tau = k2 * (t - x * phi * R / u);

    if (t < x * phi * R / u) return 0.0;

    return C0 * goldstein(eta, tau);
}