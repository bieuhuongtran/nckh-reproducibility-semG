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

disp('R09_A07_BASE_PIPELINE_PASS');

% ============================================================
% R09-A07 prediction diagnostics
% ============================================================

disp('===== R09-A07 PREDICTION DIAGNOSTICS =====');

% Reproduce exactly the random split used inside OfflinePatRec.
rand('seed',2026);
randn('seed',2026);

sigFeaturesRand = Rand_sigFeatures(sigFeatures);

[~,~,~,~,tSetA07,tOutA07,~,~] = ...
    GetSets_Stack(sigFeaturesRand,features);

nTest = size(tSetA07,1);
nOut  = size(tOutA07,2);

thresholdCounts = zeros(1,nOut+1);
argmaxCounts    = zeros(1,nOut);

correctThreshold = 0;
correctArgmax = 0;
noPrediction = 0;
multiPrediction = 0;

maxProb = zeros(nTest,1);

for i = 1:nTest

    x = NormalizeSet(tSetA07(i,:),patRec);
    x = ApplyFeatureReduction(x,patRec);

    [outMov,outVector] = OneShotPatRecClassifier(patRec,x);

    trueIdx = find(tOutA07(i,:)==1,1);

    % Diagnostic argmax classification.
    [mp,argIdx] = max(outVector);
    maxProb(i) = mp;

    argmaxCounts(argIdx) = argmaxCounts(argIdx) + 1;

    if argIdx == trueIdx
        correctArgmax = correctArgmax + 1;
    end

    % Reproduce BioPatRec threshold/round behaviour.
    if isempty(outMov) || (isscalar(outMov) && outMov==0)

        noPrediction = noPrediction + 1;
        thresholdCounts(1) = thresholdCounts(1) + 1;

    else

        valid = outMov(outMov>=1 & outMov<=nOut);

        if numel(valid) > 1
            multiPrediction = multiPrediction + 1;
        end

        mask = zeros(1,nOut);
        mask(valid) = 1;

        if numel(valid)==1
            thresholdCounts(valid+1) = ...
                thresholdCounts(valid+1) + 1;
        end

        if isequal(mask,tOutA07(i,:))
            correctThreshold = correctThreshold + 1;
        end
    end
end

thresholdAccuracy = 100*correctThreshold/nTest;
argmaxAccuracy = 100*correctArgmax/nTest;

fprintf('TEST_SAMPLES=%d\n',nTest);
fprintf('NO_PREDICTION_COUNT=%d\n',noPrediction);
fprintf('MULTI_PREDICTION_COUNT=%d\n',multiPrediction);

disp('THRESHOLD_PREDICTION_COUNTS:');
fprintf('0 = NO_PREDICTION : %d\n',thresholdCounts(1));

for k=1:nOut
    fprintf('%d = %s : %d\n', ...
        k,sigTreated.mov{k},thresholdCounts(k+1));
end

disp('ARGMAX_PREDICTION_COUNTS:');

for k=1:nOut
    fprintf('%d = %s : %d\n', ...
        k,sigTreated.mov{k},argmaxCounts(k));
end

fprintf('MEAN_MAX_SOFTMAX=%.9f\n',mean(maxProb));
fprintf('MIN_MAX_SOFTMAX=%.9f\n',min(maxProb));
fprintf('MAX_MAX_SOFTMAX=%.9f\n',max(maxProb));

fprintf('A06_REPORTED_ACCURACY_PERCENT=%.9f\n', ...
    patRec.performance.acc(end));

fprintf('MANUAL_THRESHOLD_ACCURACY_PERCENT=%.9f\n', ...
    thresholdAccuracy);

fprintf('ARGMAX_DIAGNOSTIC_ACCURACY_PERCENT=%.9f\n', ...
    argmaxAccuracy);

fprintf('THRESHOLD_ACCURACY_DELTA=%.12f\n', ...
    abs(thresholdAccuracy-patRec.performance.acc(end)));

assert(abs(thresholdAccuracy-patRec.performance.acc(end)) < 1e-8);

disp('R09_A07_RESULT=PASS');
