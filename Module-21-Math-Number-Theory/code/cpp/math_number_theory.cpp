/**
 * Math & Number Theory
 * Module 21 — Math & Number Theory
 *
 * Compile: g++ -std=c++17 -O2 -o math_number_theory math_number_theory.cpp
 */

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const ll MOD = 1e9 + 7;

// ─── Sieve ────────────────────────────────────────────────────────────────────
vector<int> sieve(int n) {
    vector<bool> is_prime(n+1, true);
    is_prime[0]=is_prime[1]=false;
    for (int i=2;i*i<=n;++i) if (is_prime[i]) for (int j=i*i;j<=n;j+=i) is_prime[j]=false;
    vector<int> primes;
    for (int i=2;i<=n;++i) if (is_prime[i]) primes.push_back(i);
    return primes;
}

// ─── Binary Exponentiation ────────────────────────────────────────────────────
ll power(ll base, ll exp, ll mod=MOD) {
    ll result=1; base%=mod;
    while (exp>0) {
        if (exp&1) result=result*base%mod;
        base=base*base%mod; exp>>=1;
    }
    return result;
}

// ─── GCD / LCM ────────────────────────────────────────────────────────────────
ll gcd(ll a, ll b) { return b?gcd(b,a%b):a; }
ll lcm(ll a, ll b) { return a/gcd(a,b)*b; }

// ─── nCr mod p ────────────────────────────────────────────────────────────────
vector<ll> fact, inv_fact;
void precompute(int n) {
    fact.resize(n+1); inv_fact.resize(n+1);
    fact[0]=1;
    for (int i=1;i<=n;++i) fact[i]=fact[i-1]*i%MOD;
    inv_fact[n]=power(fact[n],MOD-2);
    for (int i=n-1;i>=0;--i) inv_fact[i]=inv_fact[i+1]*(i+1)%MOD;
}
ll ncr(int n, int r) {
    if (r<0||r>n) return 0;
    return fact[n]*inv_fact[r]%MOD*inv_fact[n-r]%MOD;
}

int main() {
    auto primes = sieve(30);
    assert(primes[0]==2 && primes.back()==29);
    assert(power(2,10)==1024);
    assert(gcd(48,18)==6);
    assert(lcm(12,18)==36);
    precompute(100);
    assert(ncr(10,3)==120);
    cout << "All Module-21 checks passed.\n";
    return 0;
}
