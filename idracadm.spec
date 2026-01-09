Summary:	Dell iDRAC Tools (RACADM)
Name:		idracadm
Version:	11.3.0.0.795
Release:	1
License:	Dell EULA rev 23OCT2024
Group:		Base
Source0:	https://dl.dell.com/FOLDER12638439M/1/Dell-iDRACTools-Web-LX-11.3.0.0-795_A00.tar.gz?uid=499f73a9-f501-47c8-f425-fc715a2aa777&fn=Dell-iDRACTools-Web-LX-11.3.0.0-795_A00.tar.gz#/Dell-iDRACTools-Web-LX-11.3.0.0-795_A00.tar.gz
# Source0-md5:	5da34c4f7f0c51b84027aae9761e41ed
URL:		https://www.dell.com/support/home/en-us/drivers/driversdetails?driverid=mfv7t
ExclusiveArch:	%{x8664}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_sbindir		/sbin
%define		_enable_debug_packages	0

%description
Dell iDRAC Tools (RACADM)

%prep
%setup -q -c

%build
rpm2cpio iDRACTools/racadm/SLES15/x86_64/srvadmin-idracadm7-11.3.0.0-795.sles15.x86_64.rpm | cpio -idmv

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_sbindir}

cp -p opt/dell/srvadmin/bin/idracadm7 $RPM_BUILD_ROOT%{_sbindir}/idracadm7

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc COPYRIGHT.txt license.txt
%attr(755,root,root) %{_sbindir}/idracadm7
