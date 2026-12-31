# Fedora's unicorn.spec (rawhide), for EPEL, which does not have it.
# The Python bindings need setuptools 64, and EL9 has that only for Python 3.12
%if 0%{?rhel} == 9
%global python3_pkgversion 3.12
%endif

Name:           unicorn
Version:        2.1.4
Release:        1%{?dist}
Summary:        Lightweight multi-platform, multi-architecture CPU emulator framework

# GPLv2:        Most of unicorn is licensed under the GPLv2, with exception
#               being the code which followed the project's fork of QEMU.
# LGPLv2:       Portions of code from QEMU
# MIT:          Portions of code from QEMU
# BSD:          Portions of code from QEMU
License:        GPL-2.0-only AND LGPL-2.1-or-later AND MIT AND BSD-2-Clause AND BSD-3-Clause
URL:            https://www.unicorn-engine.org/
# not the archive of GitHub, which has no src/ and no pyproject.toml
Source0:        https://files.pythonhosted.org/packages/source/u/%{name}/%{name}-%{version}.tar.gz
Source1:        COPYING

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  pyproject-rpm-macros

# Much of Unicorn follows from QEMU, which the Unicorn project forked in
# 2015. Since then, the Unicorn team has applied a number of bugfixes to
# the forked QEMU code along with the modifications necessary for Unicorn.
# QEMU 2.2.1 formed the basis of this work. The Unicorn project documents
# the relationship between Unicorn and QEMU at
# http://www.unicorn-engine.org/docs/beyond_qemu.html.
Provides: bundled(qemu) = 2.2.1

%global _description %{expand:
Unicorn is a lightweight multi-platform, multi-architecture CPU emulator
framework.}

%description %_description

%package devel
Summary:        Files needed to develop applications using unicorn
Requires:       %{name} = %{version}-%{release}

%description devel
This package provides the libraries, include files, and other resources
needed for developing applications using unicorn.

%package -n python%{python3_pkgversion}-unicorn
Summary:        %{summary}
Requires:       %{name} = %{version}-%{release}
Requires:       python%{python3_pkgversion}-setuptools
%if 0%{?rhel} != 9
Requires:       python3-pkg-resources
%endif

%description -n python%{python3_pkgversion}-unicorn
This package contains python3 bindings for unicorn.

%prep
%autosetup -p1 -n %{name}-%{version}
# listed, but nothing uses it
sed -i 's/"build", //' pyproject.toml

%generate_buildrequires
%pyproject_buildrequires

cp -p %SOURCE1 .

%build
pushd src
%cmake
%cmake_build
popd

%pyproject_wheel

%install
pushd src
%cmake_install
popd

%pyproject_install

rm $RPM_BUILD_ROOT%{_libdir}/libunicorn.a
rm $RPM_BUILD_ROOT%{_libdir}/unicorn.o

%check

%files
%doc src/AUTHORS.TXT src/CREDITS.TXT src/README.md
%license COPYING
%{_libdir}/libunicorn.so.2

%files devel
%{_libdir}/libunicorn.so
%{_libdir}/pkgconfig/unicorn.pc
%{_includedir}/unicorn/

%files -n python%{python3_pkgversion}-unicorn
%{python3_sitearch}/%{name}-%{version}.dist-info/
%{python3_sitearch}/%{name}/

%changelog
* Thu Dec 31 2026 Yuki Yamaura <ymruki@gmail.com> - 2.1.4-1
- Fedora's package for EL9
