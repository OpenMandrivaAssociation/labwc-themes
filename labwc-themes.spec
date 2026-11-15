Name:           labwc-themes
Version:        0.1.0
Release:        1
Summary:        Server-Side Decoration themes for labwc
License:        CC-BY-SA-4.0
URL:            https://github.com/labwc/labwc-themes
Source:         %{url}/archive/%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  meson
Requires:       labwc

%description
A collection of Server-Side Decoration (SSD) themes for labwc, 
designed to complement popular desktop themes and icon sets.

%prep
%autosetup -p1

%build
%meson

%install
%meson_install

%files
%license LICENSE
%{_datadir}/themes/lab*/
