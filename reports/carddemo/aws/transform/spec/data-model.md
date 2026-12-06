# Data Model

*206 data entities across 13 capabilities.*

| Data Store | Type | Accessed By |
|-----------|------|-------------|
| ACCOUNT-FILE | — | AccountDataExtractionandReporting, AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| ACCOUNT-INPUT | — | AccountDataExtractionandReporting, AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration |
| ACCOUNT-OUTPUT | — | MasterDataLoadingandBranchMigration |
| ACCT-FILE | — | AccountDataExtractionandReporting, AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration |
| ACCTDAT | — | AccountProfileandPaymentAdministration, CardAuthorizationandPendingAuthorizationManagement |
| ACCTFILE-FILE | — | AccountDataExtractionandReporting, AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration |
| ACCTOUT | — | MasterDataLoadingandBranchMigration |
| ARRY-FILE | — | AccountDataExtractionandReporting |
| ARRYFILE | — | AccountDataExtractionandReporting |
| AWS.CCDA.CUSTDATA.CLUSTER | Dataset | Unassigned-Programs |
| AWS.CUSTDATA.CLUSTER | VSAM KSDS | Unassigned-Programs |
| AWS.M2.CARDDEMO.ACCTDATA.ARRYPS | Dataset | AccountDataExtractionandReporting |
| AWS.M2.CARDDEMO.ACCTDATA.IMPORT | Dataset | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.ACCTDATA.PS | Non VSAM | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.ACCTDATA.PSCOMP | Dataset | AccountDataExtractionandReporting |
| AWS.M2.CARDDEMO.ACCTDATA.VBPS | Dataset | AccountDataExtractionandReporting |
| AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS | VSAM KSDS | AccountDataExtractionandReporting, AccountProfileandPaymentAdministration, AccountStatementGenerationandDelivery, CardAuthorizationandPendingAuthorizationManagement, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDDATA.PS | Non VSAM | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX | VSAM AIX | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX.PATH | VSAM PATH | CreditCardRecordManagement |
| AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS | VSAM KSDS | CreditCardRecordManagement, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| AWS.M2.CARDDEMO.CARDXREF.IMPORT | Dataset | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDXREF.PS | Non VSAM | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX | VSAM AIX | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH | VSAM PATH | AccountProfileandPaymentAdministration, CardAuthorizationandPendingAuthorizationManagement, DailyTransactionProcessingandInterestPosting, OnlineTransactionEntryandInquiry |
| AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS | VSAM KSDS | AccountProfileandPaymentAdministration, AccountStatementGenerationandDelivery, CardAuthorizationandPendingAuthorizationManagement, DailyTransactionProcessingandInterestPosting, DailyTransactionReportingandBackup, MasterDataLoadingandBranchMigration, OnlineTransactionEntryandInquiry, Unassigned-Programs |
| AWS.M2.CARDDEMO.CBL(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.CNTL(DB2CREAT) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CNTL(DB2LTCAT) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CNTL(DB2LTTYP) | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.CPY | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.CUSTDATA.IMPORT | Dataset | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CUSTDATA.PS | Non VSAM | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS | VSAM KSDS | AccountProfileandPaymentAdministration, AccountStatementGenerationandDelivery, CardAuthorizationandPendingAuthorizationManagement, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| AWS.M2.CARDDEMO.DALYREJS | GDG Base | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| AWS.M2.CARDDEMO.DALYTRAN.PS | Non VSAM | DailyTransactionProcessingandInterestPosting |
| AWS.M2.CARDDEMO.DALYTRAN.PS.INIT | Non VSAM | DailyTransactionProcessingandInterestPosting |
| AWS.M2.CARDDEMO.DATEPARM | Non VSAM | DailyTransactionReportingandBackup |
| AWS.M2.CARDDEMO.DBRMLIB | Dataset | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DCL | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.DISCGRP.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DISCGRP.PS | Non VSAM | DailyTransactionProcessingandInterestPosting, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS | VSAM KSDS | DailyTransactionProcessingandInterestPosting |
| AWS.M2.CARDDEMO.ESDSRRDS.PS | Dataset | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.EXPORT.DATA | VSAM KSDS | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.IMPORT.ERRORS | Dataset | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| AWS.M2.CARDDEMO.JCL(INTRDRJ2) | Non VSAM | SystemOperationsandApplicationAdministration |
| AWS.M2.CARDDEMO.LISTCAT | Non VSAM | Unassigned-Programs |
| AWS.M2.CARDDEMO.LISTING(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.LOADLIB | Non VSAM | CardAuthorizationandPendingAuthorizationManagement, TransactionTypeReferenceDataMaintenance, Unassigned-Programs |
| AWS.M2.CARDDEMO.LOADLIB(ZZZZZZZZ) | — | Unassigned-Programs |
| AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| AWS.M2.CARDDEMO.STATEMNT.HTML | Dataset | AccountStatementGenerationandDelivery |
| AWS.M2.CARDDEMO.STATEMNT.PS | Dataset | AccountStatementGenerationandDelivery |
| AWS.M2.CARDDEMO.SYSTRAN | GDG Base | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| AWS.M2.CARDDEMO.TCATBALF.BKUP | GDG Base | AccountDataExtractionandReporting, Unassigned-Programs |
| AWS.M2.CARDDEMO.TCATBALF.PS | Non VSAM | DailyTransactionProcessingandInterestPosting |
| AWS.M2.CARDDEMO.TCATBALF.REPT | Non VSAM | AccountDataExtractionandReporting |
| AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS | VSAM KSDS | AccountDataExtractionandReporting, DailyTransactionProcessingandInterestPosting |
| AWS.M2.CARDDEMO.TRANCATG.PS | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.PS.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.PS.BKUP(+1) | — | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS | VSAM KSDS | DailyTransactionReportingandBackup, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANREPT | GDG Base | DailyTransactionReportingandBackup, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.BKUP | GDG Base | DailyTransactionProcessingandInterestPosting, DailyTransactionReportingandBackup, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.COMBINED | GDG Base | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.DALY | GDG Base | DailyTransactionReportingandBackup, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.IMPORT | Dataset | MasterDataLoadingandBranchMigration |
| AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX | VSAM AIX | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS | VSAM KSDS | AccountProfileandPaymentAdministration, AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, DailyTransactionReportingandBackup, MasterDataLoadingandBranchMigration, OnlineTransactionEntryandInquiry, Unassigned-Programs |
| AWS.M2.CARDDEMO.TRANTYPE.BKUP | GDG Base | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.BKUP(+1) | — | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.PS | Non VSAM | TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS | VSAM KSDS | DailyTransactionReportingandBackup, TransactionTypeReferenceDataMaintenance |
| AWS.M2.CARDDEMO.TRXFL.SEQ | Dataset | AccountStatementGenerationandDelivery |
| AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS | VSAM KSDS | AccountStatementGenerationandDelivery |
| AWS.M2.CARDDEMO.USRSEC.PS | Non VSAM | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS | VSAM ESDS | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS | VSAM KSDS | UserSecurityProfileManagement |
| AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS | VSAM RRDS | UserSecurityProfileManagement |
| AWS.M2.CARDEMO.FTP.TEST | Dataset | SystemOperationsandApplicationAdministration |
| AWS.M2.CARDEMO.FTP.TEST.BKUP | Dataset | SystemOperationsandApplicationAdministration |
| AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR | Dataset | SystemOperationsandApplicationAdministration |
| AWS.M2.CICSLOAD(IMSMQPGM) | Dataset | Unassigned-Programs |
| AWS.M2.COBCOPY | Dataset | Unassigned-Programs |
| AWS.M2.COBOL.SRC(IMSMQPGM) | Dataset | Unassigned-Programs |
| AWS.M2.LBD.TXT2PDF.EXEC | Dataset | AccountStatementGenerationandDelivery |
| C-TR-TYPE-BACKWARD | — | TransactionTypeReferenceDataMaintenance |
| C-TR-TYPE-FORWARD | — | TransactionTypeReferenceDataMaintenance |
| CARD-FILE | — | MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CARD-INPUT | — | MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CARD-OUTPUT | — | MasterDataLoadingandBranchMigration |
| CARDAIX | — | CreditCardRecordManagement |
| CARDDAT | — | CreditCardRecordManagement |
| CARDDEMO.AUTHFRDS | DB2 | CardAuthorizationandPendingAuthorizationManagement |
| CARDDEMO.TRANSACTION_TYPE | DB2 | TransactionTypeReferenceDataMaintenance |
| CARDDEMO.TRANSACTION_TYPE_CATEGORY | DB2 | TransactionTypeReferenceDataMaintenance |
| CARDFILE-FILE | — | MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CARDOUT | — | MasterDataLoadingandBranchMigration |
| CCXREF | — | CardAuthorizationandPendingAuthorizationManagement, OnlineTransactionEntryandInquiry |
| CEE.SCEELKED | Dataset | Unassigned-Programs |
| CEE.SCEELKEX | Dataset | Unassigned-Programs |
| CEE.SCEEMAC | Dataset | Unassigned-Programs |
| CEE.SCEERUN | — | TransactionTypeReferenceDataMaintenance, Unassigned-Programs |
| CEE.SCEERUN2 | — | Unassigned-Programs |
| CEE.SCEESAMP | Dataset | Unassigned-Programs |
| CICSTS.CICS.SDFHCOB | Dataset | Unassigned-Programs |
| CICSTS.CICS.SDFHLOAD | Missing [Dataset, PDS] | Unassigned-Programs |
| CSF.SCSFMOD0 | Dataset | Unassigned-Programs |
| CUST-FILE | — | AccountStatementGenerationandDelivery, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CUSTDAT | — | AccountProfileandPaymentAdministration, CardAuthorizationandPendingAuthorizationManagement |
| CUSTFILE-FILE | — | AccountStatementGenerationandDelivery, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CUSTOMER-FILE | — | AccountStatementGenerationandDelivery, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CUSTOMER-INPUT | — | AccountStatementGenerationandDelivery, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| CUSTOMER-OUTPUT | — | MasterDataLoadingandBranchMigration |
| CUSTOUT | — | MasterDataLoadingandBranchMigration |
| CXACAIX | — | AccountProfileandPaymentAdministration, CardAuthorizationandPendingAuthorizationManagement, OnlineTransactionEntryandInquiry |
| DALYREJS-FILE | — | DailyTransactionProcessingandInterestPosting |
| DALYTRAN | — | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| DALYTRAN-FILE | — | DailyTransactionProcessingandInterestPosting, Unassigned-Programs |
| DATE-PARMS-FILE | — | DailyTransactionReportingandBackup |
| DATEPARM | — | DailyTransactionReportingandBackup |
| DBPAUTP0/PAUTDTL1 | — | CardAuthorizationandPendingAuthorizationManagement |
| DBPAUTP0/PAUTSUM0 | — | CardAuthorizationandPendingAuthorizationManagement |
| DBRMLIB | — | Unassigned-Programs |
| DISCGRP-FILE | — | DailyTransactionProcessingandInterestPosting |
| ERROR-OUTPUT | — | MasterDataLoadingandBranchMigration |
| ERROUT | — | MasterDataLoadingandBranchMigration |
| EXPFILE | — | MasterDataLoadingandBranchMigration |
| EXPORT-INPUT | — | MasterDataLoadingandBranchMigration |
| EXPORT-OUTPUT | — | MasterDataLoadingandBranchMigration |
| GDDM.SADMMOD | Dataset | Unassigned-Programs |
| HTML-FILE | — | AccountStatementGenerationandDelivery |
| HTMLFILE | — | AccountStatementGenerationandDelivery |
| IMS.DBDLIB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| IMS.PROCLIB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| IMS.PSBLIB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| IMS.SDFSRESL | Dataset | CardAuthorizationandPendingAuthorizationManagement, Unassigned-Programs |
| INFILE1 | — | CardAuthorizationandPendingAuthorizationManagement |
| INFILE2 | — | CardAuthorizationandPendingAuthorizationManagement |
| INPFILE | Dataset | TransactionTypeReferenceDataMaintenance |
| ISP.SISPLOAD | Dataset | Unassigned-Programs |
| MQ.SCSQCOBC | Dataset | Unassigned-Programs |
| MQ.SCSQLOAD | Dataset | Unassigned-Programs |
| OEM.CICSTS.DFHCSD | Dataset | SystemOperationsandApplicationAdministration |
| OEM.CICSTS.V05R06M0.CICS.SDFHCOB | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHCOB(DFHEILIC) | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHLOAD | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHMAC | Dataset | Unassigned-Programs |
| OEM.CICSTS.V05R06M0.CICS.SDFHSAMP(DFHEILID) | Dataset | Unassigned-Programs |
| OEM.DB2.DAZ1.SDSNLOAD | Dataset | TransactionTypeReferenceDataMaintenance, Unassigned-Programs |
| OEM.IMS.IMSP.DBDLIB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.PAUTHDB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.PAUTHDBX | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.PSBLIB | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.RECON1 | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.RECON2 | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEM.IMS.IMSP.RECON3 | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OEMA.DB2.VERSIONA.SDSNLOAD | Dataset | TransactionTypeReferenceDataMaintenance |
| OEMA.IMS.IMSP.SDFSRESL | Missing [Dataset, PDS] | CardAuthorizationandPendingAuthorizationManagement |
| OEMA.IMS.IMSP.SDFSRESL.V151 | — | CardAuthorizationandPendingAuthorizationManagement |
| OEMPP.IMS.V15R01MB.PROCLIB(DFSVSMDB) | Dataset | CardAuthorizationandPendingAuthorizationManagement |
| OPFILE1 | — | CardAuthorizationandPendingAuthorizationManagement |
| OPFILE2 | — | CardAuthorizationandPendingAuthorizationManagement |
| OUT-FILE | — | AccountDataExtractionandReporting, AccountStatementGenerationandDelivery |
| OUTFIL1 | — | CardAuthorizationandPendingAuthorizationManagement |
| OUTFIL2 | — | CardAuthorizationandPendingAuthorizationManagement |
| OUTFILE | — | AccountDataExtractionandReporting |
| REPORT-FILE | — | DailyTransactionReportingandBackup |
| STMT-FILE | — | AccountStatementGenerationandDelivery |
| STMTFILE | — | AccountStatementGenerationandDelivery |
| SYS1.LINKLIB | Dataset | Unassigned-Programs |
| SYS1.MACLIB | Dataset | Unassigned-Programs |
| SYSCIN | — | Unassigned-Programs |
| SYSIBM.SYSDUMMY1 | — | TransactionTypeReferenceDataMaintenance |
| SYSIN | — | Unassigned-Programs |
| SYSLIN | — | Unassigned-Programs |
| SYSLMOD | — | Unassigned-Programs |
| SYSPRINT | — | Unassigned-Programs |
| SYSPUNCH | — | Unassigned-Programs |
| SYSUT1 | — | Unassigned-Programs |
| SYSUT2 | — | Unassigned-Programs |
| TCATBAL-FILE | — | DailyTransactionProcessingandInterestPosting |
| TR-RECORD | — | TransactionTypeReferenceDataMaintenance |
| TRANCATG-FILE | — | DailyTransactionReportingandBackup, TransactionTypeReferenceDataMaintenance |
| TRANSACT | — | AccountProfileandPaymentAdministration, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration, OnlineTransactionEntryandInquiry |
| TRANSACT-FILE | — | DailyTransactionProcessingandInterestPosting, DailyTransactionReportingandBackup, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| TRANSACTION-INPUT | — | DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration |
| TRANSACTION-OUTPUT | — | MasterDataLoadingandBranchMigration |
| TRANTYPE-FILE | — | DailyTransactionReportingandBackup, TransactionTypeReferenceDataMaintenance |
| TRNX-FILE | — | AccountStatementGenerationandDelivery |
| TRNXFILE | — | AccountStatementGenerationandDelivery |
| TRNXOUT | — | MasterDataLoadingandBranchMigration |
| USRSEC | — | UserSecurityProfileManagement |
| VBRC-FILE | — | AccountDataExtractionandReporting |
| VBRCFILE | — | AccountDataExtractionandReporting |
| XREF-FILE | — | AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, DailyTransactionReportingandBackup, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| XREF-INPUT | — | AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| XREF-OUTPUT | — | MasterDataLoadingandBranchMigration |
| XREFFILE-FILE | — | AccountStatementGenerationandDelivery, DailyTransactionProcessingandInterestPosting, MasterDataLoadingandBranchMigration, Unassigned-Programs |
| XREFOUT | — | MasterDataLoadingandBranchMigration |
| XXXXXXXX.PROD.LOADLIB | — | CardAuthorizationandPendingAuthorizationManagement |
