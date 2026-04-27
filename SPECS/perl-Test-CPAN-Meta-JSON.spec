Name:           perl-Test-CPAN-Meta-JSON
Version:        0.16
Release:        1%{?dist}
Summary:        Validate META.json files in CPAN distributions
Summary(ru):    Проверка файлов META.json в CPAN-дистрибутивах

License:        Artistic-2.0
URL:            https://metacpan.org/release/Test-CPAN-Meta-JSON
Source0:        https://cpan.metacpan.org/modules/by-module/Test/Test-CPAN-Meta-JSON-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(IO::File)
BuildRequires:  perl(JSON) >= 2.15
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::Builder::Tester)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

# RU: Дополнительные тесты (валидация документации/зависимостей) — отключены как в исходнике.
# EN: Additional tests (docs/prereqs validation) — disabled as in the original.
# BuildRequires:  perl(Test::CPAN::Meta)
# BuildRequires:  perl(Test::Pod) >= 1.00
# BuildRequires:  perl(Test::Pod::Coverage) >= 0.08

%description
Test::CPAN::Meta::JSON provides validation tests for META.json files included in
CPAN distributions. It ensures that JSON metadata adheres to the CPAN Meta
Specification as defined by CPAN::Meta.

%description -l ru
Test::CPAN::Meta::JSON предоставляет тесты для проверки META.json в
CPAN-дистрибутивах и гарантирует соответствие JSON-метаданных спецификации
CPAN Meta (CPAN::Meta).

%prep
%setup -q -n Test-CPAN-Meta-JSON-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
export HARNESS_OPTIONS=j$(perl -e 'if ($ARGV[0] =~ /.*-j([0-9][0-9]*).*/) {print $1} else {print 1}' -- '%{?_smp_mflags}')
%{__make} test AUTOMATED_TESTING=1

%files -f %{name}.files
%license LICENSE
%doc Changes README examples/

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
