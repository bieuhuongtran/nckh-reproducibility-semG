repo = fullfile(getenv('HOME'),'nckh_artifacts','R10_HDC_EMG');
cd(repo);

fprintf('===== R10-A03 EXACT FIGURE-5 SUBJECT-1 =====\n');

load('dataset.mat');
ICRC;

learningFrac = 0.25;
downSampRate = 1;
D = 10000;
percision = 1;
cuttingAngle = 0.9;
N = 1;

fprintf('RAW_DATA_SIZE=%dx%d\n',size(COMPLETE_1,1),size(COMPLETE_1,2));
fprintf('RAW_LABEL_SIZE=%dx%d\n',size(LABEL_1,1),size(LABEL_1,2));

[iMch,chAM] = initItemMemories(D,21);

[TS_COMPLETE_1,L_TS_COMPLETE_1] = ...
    downSampling(COMPLETE_1,LABEL_1,downSampRate);

[L_SAMPL_DATA_1,SAMPL_DATA_1] = ...
    genTrainData(TS_COMPLETE_1,L_TS_COMPLETE_1,learningFrac,'-------');

fprintf('TRAIN_SIZE=%dx%d\n',size(SAMPL_DATA_1,1),size(SAMPL_DATA_1,2));
fprintf('TEST_SIZE=%dx%d\n',size(TS_COMPLETE_1,1),size(TS_COMPLETE_1,2));

tic;
[numpat_1,hdc_model_1] = ...
    hdctrain(L_SAMPL_DATA_1,SAMPL_DATA_1, ...
             iMch,chAM,D,N,percision,cuttingAngle);
train_time = toc;

tic;
[accExcTrnz,acc_hdc_1] = ...
    hdcpredict(L_TS_COMPLETE_1,TS_COMPLETE_1, ...
               hdc_model_1,iMch,chAM,D,N,percision);
test_time = toc;

fprintf('NUMPAT=');
fprintf('%d ',numpat_1);
fprintf('\n');

fprintf('ACC_EXCLUDING_TRAINING=%.12f\n',accExcTrnz);
fprintf('HDC_ACCURACY=%.12f\n',acc_hdc_1);
fprintf('TRAIN_TIME_SEC=%.6f\n',train_time);
fprintf('TEST_TIME_SEC=%.6f\n',test_time);

assert(isfinite(acc_hdc_1));
assert(acc_hdc_1 >= 0 && acc_hdc_1 <= 1);

disp('R10_A03_RESULT=PASS');
