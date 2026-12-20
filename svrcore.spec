%define	nspr_version	4.6.4
%define	nspr_evr	1:%{nspr_version}
%define	nss_version	3.11.4
%define	nss_evr		1:%{nss_version}
Summary:	svrcore library for secure PIN handling using NSS crypto
Summary(pl.UTF-8):	Biblioteka svrcore do bezpiecznej obsługi PIN-ów przy użyciu NSS
Name:		svrcore
Version:	4.1.3
Release:	2
License:	MPL v1.1 or GPL v2+ or LGPL v2.1+
Group:		Libraries
Source0:	https://github.com/389ds/svrcore/archive/%{name}-%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	0700e2587b714582d3796becfa64a4ab
URL:		https://github.com/389ds/svrcore
BuildRequires:	autoconf >= 2.69
BuildRequires:	automake >= 1:1.13.4
BuildRequires:	libtool >= 2:2.4.2
BuildRequires:	nspr-devel >= %{nspr_evr}
BuildRequires:	nss-devel >= %{nss_evr}
BuildRequires:	pkgconfig
BuildRequires:	systemd-devel
Requires:	nspr%{?_isa} >= %{nspr_evr}
Requires:	nss%{?_isa} >= %{nss_evr}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
svrcore provides applications with several ways to handle secure PIN
storage e.g. in an application that must be restarted, but needs the
PIN to unlock the private key and other crypto material, without user
intervention. svrcore uses the facilities provided by NSS.

%description -l pl.UTF-8
svrcore udostępnia aplikacjom kilka sposobów obsługi bezpiecznego
przechowywania PIN-ów, np. w aplikacji, która musi być zrestartowana,
ale wymaga PIN-u do odblokowania klucza prywatnego i innych danych
kryptograficznych bez interwencji użytkownika. svrcore wykorzystuje
funkcje udostępniane przez bibliotekę NSS.

%package devel
Summary:	Header files for svrcore library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki svrcore
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	nspr-devel%{?_isa} >= %{nspr_evr}
Requires:	nss-devel%{?_isa} >= %{nss_evr}

%description devel
Header files for svrcore library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki svrcore.

%package static
Summary:	Static svrcore library
Summary(pl.UTF-8):	Statyczna biblioteka svrcore
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static svrcore library.

%description static -l pl.UTF-8
Statyczna biblioteka svrcore.

%prep
%setup -q -n %{name}-%{name}-%{version}

%build
%{__libtoolize}
%{__aclocal}
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	--with-systemd

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libsvrcore.la

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE NEWS README
%{_libdir}/libsvrcore.so.*.*.*
%ghost %{_libdir}/libsvrcore.so.0

%files devel
%defattr(644,root,root,755)
%{_libdir}/libsvrcore.so
%{_includedir}/svrcore.h
%{_pkgconfigdir}/svrcore.pc

%files static
%defattr(644,root,root,755)
%{_libdir}/libsvrcore.a
