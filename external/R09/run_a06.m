pkg load signal;

repo = fullfile(getenv('HOME'),'nckh_artifacts','R09_biopatrec');
compat = fullfile(getenv('HOME'),'nckh_reproducibility','external','R09','compat');

cd(repo);
addpath(genpath(repo));
addpath(compat,'-begin');

fprintf('foptions_exist=%d\n',exist('foptions'));
fprintf('foptions_path=%s\n',which('foptions'));

rand('seed',2026);
randn('seed',2026);

s = load('SigRecordings/SNR/test.mat');
recSession = s.recSession;

if length(recSession.nCh) == 1
    recSession.nCh = 1:recSession.nCh;
end

sigTreated = RemoveTransient_cTp(recSession,0.7);
sigTreated = AddRestAsMovement(sigTreated,recSession);

sigTreated.eCt = sigTreated.cT * sigTreated.cTp;
sigTreated.tW = 0.2;
sigTreated.wOverlap = 0.05;
sigTreated.twSegMethod = 'Overlapped Cons';
sigTreated.fFilter = 'None';
sigTreated.sFilter = 'None';

nw = fix((sigTreated.cT*sigTreated.cTp*sigTreated.nR) ...
     / sigTreated.wOverlap) ...
     - ceil(sigTreated.tW/sigTreated.wOverlap);

sigTreated.trSets = fix(0.4*nw);
sigTreated.vSets  = fix(0.2*nw);
sigTreated.tSets  = fix(0.4*nw);

while sigTreated.trSets + sigTreated.vSets + sigTreated.tSets < nw
    sigTreated.tSets = sigTreated.tSets + 1;
end

sigTreated.nW = nw;

[trData,vData,tData] = GetData(sigTreated);

features = {'tmabs';'twl';'tzc';'tslpch2';'tcard'};
nM = sigTreated.nM;

fprintf('TRAIN_WINDOWS=%d\n',sigTreated.trSets*nM);
fprintf('VALIDATION_WINDOWS=%d\n',sigTreated.vSets*nM);
fprintf('TEST_WINDOWS=%d\n',sigTreated.tSets*nM);

for m=1:nM
    for i=1:sigTreated.trSets
        trFeatures(i,m) = GetSigFeatures( ...
            trData(:,:,m,i),sigTreated.sF,'None',features);
    end
end

for m=1:nM
    for i=1:sigTreated.vSets
        vFeatures(i,m) = GetSigFeatures( ...
            vData(:,:,m,i),sigTreated.sF,'None',features);
    end
end

for m=1:nM
    for i=1:sigTreated.tSets
        tFeatures(i,m) = GetSigFeatures( ...
            tData(:,:,m,i),sigTreated.sF,'None',features);
    end
end

sigFeatures.sF       = sigTreated.sF;
sigFeatures.tW       = sigTreated.tW;
sigFeatures.wOverlap = sigTreated.wOverlap;
sigFeatures.nCh      = sigTreated.nCh;
sigFeatures.mov      = sigTreated.mov;
sigFeatures.dev      = sigTreated.dev;
sigFeatures.fFilter  = 'None';
sigFeatures.sFilter  = 'None';

sigFeatures.trSets = sigTreated.trSets;
sigFeatures.vSets  = sigTreated.vSets;
sigFeatures.tSets  = sigTreated.tSets;

sigFeatures.eTrSets = sigTreated.trSets;
sigFeatures.eVSets  = sigTreated.vSets;
sigFeatures.eTSets  = sigTreated.tSets;

sigFeatures.trFeatures = trFeatures;
sigFeatures.vFeatures  = vFeatures;
sigFeatures.tFeatures  = tFeatures;

disp('START_OFFLINE_PATREC');

patRec = OfflinePatRec( ...
    sigFeatures, ...
    features, ...
    true, ...
    'Select Normalization', ...
    'NetLab MLP', ...
    'softmax', ...
    [], ...
    'All Mov', ...
    'Single Classifier', ...
    false, ...
    'Select Reduc./Selec.');

disp('END_OFFLINE_PATREC');

fprintf('TRAINED_ALGORITHM=%s\n',patRec.patRecTrained.algorithm);
fprintf('TRAIN_TIME_SEC=%.6f\n',patRec.trTime);
fprintf('MEAN_TEST_TIME_SEC=%.9f\n',patRec.tTime);

disp('ACCURACY_PERCENT_PER_CLASS_AND_OVERALL:');
disp(patRec.performance.acc');

fprintf('OVERALL_ACCURACY_PERCENT=%.6f\n', ...
    patRec.performance.acc(end));

disp('F1_PER_CLASS_AND_OVERALL:');
disp(patRec.performance.f1');

fprintf('OVERALL_F1=%.9f\n', ...
    patRec.performance.f1(end));

assert(strcmp(patRec.patRecTrained.algorithm,'NetLab MLP'));
assert(isfinite(patRec.performance.acc(end)));

disp('R09_A06_RESULT=PASS');
