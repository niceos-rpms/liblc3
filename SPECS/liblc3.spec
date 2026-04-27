Name:           liblc3
Version:        1.1.3
Release:        1%{?dist}
Summary:        Low Complexity Communication Codec (LC3)
Summary(ru):    Кодек связи низкой сложности (LC3)

License:        Apache-2.0
URL:            https://github.com/google/liblc3
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/liblc3/raw/rawhide/f/0001-Revert-build-fix-rpath-issue.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  python3-devel

%description
The Low Complexity Communication Codec (LC3) is used by Bluetooth as the codec
for LE Audio. It enables high quality audio over the low bandwidth connections
provided by Bluetooth LE.

%description -l ru
Low Complexity Communication Codec (LC3) используется в Bluetooth в качестве
кодека для LE Audio. Он обеспечивает высокое качество звука при низкой
пропускной способности соединений Bluetooth LE.

%package        devel
Summary:        Development package for %{name}
Summary(ru):    Пакет для разработки под %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Files for development with %{name}.

%description -l ru -n %{name}-devel
Файлы для разработки с использованием %{name}.

%package        -n python3-lc3
Summary:        Python3 bindings for %{name}
Summary(ru):    Привязки Python3 для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
BuildArch:      noarch

%description -n python3-lc3
Python3 bindings for %{name}.

%description -l ru -n python3-lc3
Привязки Python3 для %{name}.

%package        utils
Summary:        Utilities for %{name}
Summary(ru):    Утилиты для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
Utilities for command line use of and testing the %{name} library.

%description -l ru -n %{name}-utils
Утилиты для использования и тестирования библиотеки %{name} из командной строки.

%prep
%autosetup -p1

%build
%meson -Dtools=true -Dpython=true
%meson_build

%install
%meson_install

%check
%meson_test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%{_libdir}/liblc3.so.1{,.*}

%files devel
%{_includedir}/lc3*
%{_libdir}/pkgconfig/lc3.pc
%{_libdir}/liblc3.so

%files -n python3-lc3
%{python3_sitelib}/lc3.py
%pycached %{python3_sitelib}/lc3.py

%files utils
%{_bindir}/dlc3
%{_bindir}/elc3

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
