/**
 * String Algorithms: KMP, Z-Algorithm, Manacher
 * Module 20 — String Algorithms
 *
 * Compile: g++ -std=c++17 -O2 -o string_algorithms string_algorithms.cpp
 */

#include <bits/stdc++.h>
using namespace std;

// ─── KMP ──────────────────────────────────────────────────────────────────────
vector<int> buildLPS(const string& pat) {
    int m=pat.size(); vector<int> lps(m,0);
    int len=0, i=1;
    while (i<m) {
        if (pat[i]==pat[len]) { lps[i++]=++len; }
        else { if (len) len=lps[len-1]; else lps[i++]=0; }
    }
    return lps;
}

vector<int> kmpSearch(const string& text, const string& pat) {
    auto lps=buildLPS(pat);
    int n=text.size(), m=pat.size();
    vector<int> matches; int i=0,j=0;
    while (i<n) {
        if (text[i]==pat[j]){i++;j++;}
        if (j==m){matches.push_back(i-j);j=lps[j-1];}
        else if (i<n&&text[i]!=pat[j]){if(j) j=lps[j-1]; else i++;}
    }
    return matches;
}

// ─── Z-Algorithm ──────────────────────────────────────────────────────────────
vector<int> zFunction(const string& s) {
    int n=s.size(); vector<int> z(n,0);
    for (int i=1,l=0,r=0;i<n;++i) {
        if (i<r) z[i]=min(r-i,z[i-l]);
        while (i+z[i]<n && s[z[i]]==s[i+z[i]]) z[i]++;
        if (i+z[i]>r){l=i;r=i+z[i];}
    }
    return z;
}

vector<int> zSearch(const string& text, const string& pat) {
    int m=pat.size();
    string combined=pat+"$"+text;
    auto z=zFunction(combined);
    vector<int> res;
    for (int i=m+1;i<(int)combined.size();++i)
        if (z[i]>=(int)m) res.push_back(i-m-1);
    return res;
}

// ─── Manacher ─────────────────────────────────────────────────────────────────
string longestPalinManacher(const string& s) {
    string t="#"; for (char c:s){t+=c;t+='#';}
    int n=t.size(); vector<int> p(n,0);
    for (int i=0,c=0,r=0;i<n;++i) {
        if (i<r) p[i]=min(r-i,p[2*c-i]);
        while (i+p[i]+1<n && i-p[i]-1>=0 && t[i+p[i]+1]==t[i-p[i]-1]) p[i]++;
        if (i+p[i]>r){c=i;r=i+p[i];}
    }
    int maxR=*max_element(p.begin(),p.end());
    int center=max_element(p.begin(),p.end())-p.begin();
    int start=(center-maxR)/2;
    return s.substr(start, maxR);
}

int main() {
    auto m=kmpSearch("AABAACAADAABAABA","AABA");
    assert((m==vector<int>{0,9,12}));
    auto z=zSearch("AABAACAADAABAABA","AABA");
    assert((z==vector<int>{0,9,12}));
    assert(longestPalinManacher("racecar")=="racecar");
    cout << "All Module-20 checks passed.\n";
    return 0;
}
