"use strict";
// node collatz/checks/weights.js
const {covers}=require("./branching.js");
const S=100000, D=7n, P=69984;
const extra=[
  [216,15,"ooEHAqoooooEBAqBAqooooooooEBBABBqAAqoooCEAqoooooEqCqAAqoBqooooEFAABqoooooCAAqooCqoooCqCqoCqooCqCqooCqCqCqAAq"],
  [3888,3165,"ooMCDBAqooooooooooooCCBAABqAABqooooooDCBAqooooJACAAAqFqAAqoooooooIABACCAqooooA"],
  [648,87,"oooKBBBqooooooooDCBAqooooDCBABACAqooooooICAAABqoooooGADBAAqoooGBAqooABqoo"],
  [3888,1509,"oHIEAqoooooooooooDCABCBAAAqoCAqooooCCqAAqoooooDACBBqoooKqCqAAqooo"],
  [3888,1077,"oLDABqooooooooDCBAqoooooCEACqCqACCAqooooooDAEAqoooEBBAAqooo"],
  [1296,1059,"ooAHBBqoooooFqoCqAAqooHCAAqoooooooGACAAAqooooooDCqCqCqAAqo"],
  [1296,1149,"ooGCIAqooooooooooCqACBAqBAqBAAqooooooCAEAqoooEFqAAAqoooA"],
  [7776,3057,"oFAHAqooooooEDABqoooFqoooooEBDCDAAqCAqoooooooAABBABqoo"],
  [648,267,"oEIAqooooFqoCqAAqAqoooooFDFqAAqoooooEqAAqoooCqACBAqoo"],
  [7776,3633,"oLCDAqooooooooooECBACAABBqooooooooAABAABBAAqoooooAB"],
  [3888,2661,"oNCDAqoooooooooooDCBACABAAqooCAqBAqooooooDEBAAqoo"],
  [648,555,"ooFHAqoooooEBAqBAqoooooDCqooCqCqCqAAqooABAqoooA"],
  [648,303,"ooKBqooEqCqAAqoooooGABBqooooooCACDAAqooDqAAqoo"],
  [1296,411,"oooMBBAqooooooDCqAAqooooDACDAAqooooooEqCqCqAAq"],
  [3888,897,"ooHJACAqoooooDqAAqooooooDCDABAAqoooGBAqooABqoo"],
  [3888,2337,"ooHDCDAqooooooGqCqAAqooooooHBAAAABqooDABqooo"],
  [1296,681,"oooEDCAqoooFqAAqooooooGAFAAAqoooKqCqAAqoooC"],
  [3888,177,"oDJBAqooooooAAJABqoooooHBqACAqoooooABBCAqoo"],
  [648,591,"ooKBqAAqoooooEDFqAAqoooooEqAAqoooCqACBAqoo"],
  [3888,573,"ooGCCEAqoooooEqCqAAqooooooCAEAqooIAAAqoooA"],
  [3888,429,"ooGCCAAqoooooooBBAqoooIABAAHAqooooABBqoooA"],
  [3888,1329,"ooHDGqoCqAAqooooooooDCBBqAABqoooCGqAAqooo"],
  [1296,1131,"oooMDAABqooooooDqAABqAAqoooooCqoCqoCqAAq"],
  [3888,1545,"ooGBDEAqoooooGqCqAAqBqoooooooCAACEAAqooo"],
  [3888,933,"oLFqAAqooooooDCqAAqooooDEFBqooEqCqAAqooo"],
  [3888,1815,"oooHIABAAqooooooooJCAAABqooooCqoGABAAqoo"],
  [7776,1905,"oJFqAAqoooooooAABBKqooDqCqAAqooooDqAAqoo"],
  [1296,483,"ooMBqooCCqAAqooooooCCqoCqAGqoCqoCqAAqoo"],
  [648,159,"oEABqooooooEHqAAqoooHAqoFqCqAAqooCAqoo"],
  [3888,465,"ooHBBDAqoooooooDAEAAAqooooooFqoCqCqAAq"],
  [3888,2229,"oLFqooDqCqAAqoooEAAqooooooDIqCqAABqooo"],
  [648,105,"ooIEAAqooooooHBqACBAqoooooHEqCqAAqoo"],
  [648,375,"ooEBCAqooooEDAqoooCCBAqoooooGCAAAqoo"],
  [3888,33,"ooHDEAAqoooooCCBAAqoooooooFqoCqCqAAq"],
  [3888,2193,"ooHDGqAAqooooDEAAqooooooHEqCqAABqooo"],
  [3888,1041,"ooPAADAqoooCCAqooooooooJAAAAAqooCAqo"],
  [3888,1113,"ooGJAABqoooooDqAAqDAqoooooEBAABqooo"],
  [3888,3885,"ooEJBqooCCqAAqoooooooICCqAADAqooooA"],
  [648,537,"ooIGqoCqAAqooooCCBAqoooooHCAAAqoo"],
  [1296,843,"oooCEBDAqooooooEqoCqAAqooGABAAqoo"],
  [1296,1275,"oooGDDAAqoooooEqAAqooooCqCqoCqAAq"],
  [3888,1581,"oAOqAAqooooDqAAqooooGBqooEqAAAqoo"],
  [3888,1797,"oHGBAqooABqooooooDEFBqooCCqAAqooo"],
  [3888,2301,"ooGCADAqoooooooCAEAqooGBACAqooooA"],
  [3888,2625,"ooHBBBBqooooDGqAAqoooooEBACAqooo"],
  [7776,3453,"ooEDBABqoooooooCAEAqooKqAAAqoooA"],
  [7776,5181,"ooEJBqAAqoooooooCAEAqooGBAAqoooA"],
  [23328,15189,"oCEHBAqooABqooooKqAAqooooDqAAqoo"],
  [3888,969,"ooGBBBqooooCGqAAqoooooFBqACAqoo"],
  [7776,6801,"ooIBBBqooooCGqAAqoooooFBqACAqoo"],
  [23328,7413,"oCELqooDqCqAAqooooDqAAqoDAqoooo"],
  [23328,11985,"ooECAEEAqoooooFqCqAAqBqooooooAB"],
  [23328,14883,"ooBDCEqoCqAAqooooooooDGCCqAAqoo"],
  [23328,9069,"ooFJBqAAqoooooooJCAEBAABqoooooA"],
  [3888,501,"oHKqAAqooooDqAAqoooooDIqAAAqoo"],
  [3888,2265,"ooGBBBqoooJAAAqooooooFBqACAqoo"],
  [3888,825,"ooCCACAqooIAqooooooEFqAAAqoooC"],
  [23328,7377,"ooKGqCqAABqooooooooDAACEAAqooo"],
  [23328,14037,"oCEFEAqooooooAADAAAqoooooooABA"],
  [1296,699,"oooCEDAqoooCCBAqoooooGCAAAqoo"],
  [3888,285,"oAOqooDqCqAAqooooDqAAqoDAqooo"],
  [3888,393,"ooIEAABqooooooooIAAAAAqooCAqo"],
  [23328,5577,"ooooKDCqAAqoooAqoCAAqAHAqoooo"],
  [3888,2877,"ooGCCCAqoooooooICAACBAqooooA"],
  [7776,6945,"oooCECCAqoooooooCGABAABqoooB"],
  [23328,22929,"ooIBBDAAqoooooEGqAAqoCAqoooo"],
  [23328,13425,"ooIDGqCqAAqoooooooHCAAABqooo"],
  [23328,3849,"ooCCAALAqoooooooACBCCBAqoooo"],
  [3888,249,"ooIECqAAqooooooHEqCqAABqooo"],
  [3888,519,"ooGIqCqAAqooooooCqoGABAAqoo"],
  [3888,2985,"ooGJAAAqoooooooDAEACqAAqooo"],
  [23328,22659,"ooBDCCAAqooooooooDGCCqAAqoo"],
  [23328,22677,"oGDBABqoooooEqACAqooooooABA"],
  [7776,6621,"ooGCABBqoooooooIABAABqoooA"],
  [23328,3093,"oICGqAAqoooooooDEFBqAAqooo"],
  [23328,2121,"ooGBFqAABqooooooEFBqAAqooo"],
  [23328,6009,"ooGBHBqAAqooooooEFBqAAqooo"],
  [23328,13785,"ooGBFqAABqooooooEFBqAAqooo"],
  [23328,11625,"ooGBBBAqooooooHCCqCqAAqooo"],
  [23328,19401,"ooGHBAAqooooooFBBCAAAqoooo"],
  [23328,1725,"oGADBAqoooooooIABAADAqoooo"],
  [1296,717,"ooGCABqooooooICCqAABqoooA"],
  [3888,2841,"ooICBAAqooooECBAqooBBqooo"],
  [3888,2409,"ooIGqCqAAqooooooHEqAAAqoo"],
  [3888,1437,"oGEqoCqAAqooooooICCqAAqoo"],
  [3888,609,"ooHBFqooDqCqAAqoooDAAqooo"],
  [3888,3201,"ooHBFqAAqoooooIqCqAABqooo"],
  [3888,1257,"ooGBFqAAqoooooIqCqAABqooo"],
  [3888,2553,"ooGBFqooDqCqAAqoooDAAqooo"],
  [23328,9501,"oAAGEAqoooooFqCqAAqBqoooo"],
  [23328,21165,"oAAGEAqoooooFqCqAAqBqoooo"],
  [23328,3669,"oCAGEAqoooooFqCqAAqBqoooo"],
  [23328,5649,"ooIDEAAAqoooooEEAAAqoooo"],
  [23328,11157,"oCAEIAqooooHBqAAqoAqoooo"],
  [23328,14613,"oCGAIAqooooHBqAAqoAqoooo"],
  [23328,7737,"ooGBBBAqoooooooEqCqAABqo"],
  [23328,23289,"ooGBBBAqoooooooEqCqAABqo"],
  [3888,3705,"ooIEAAAqooooooHEqAAAqoo"],
  [3888,3111,"oEABAqooooooCqoGABAAqoo"],
  [23328,213,"oCGCAAqooooooIEqAAAqooo"],
  [23328,17277,"oAGADAqooooooCGCqAAqooo"],
  [23328,11445,"oCGADAqooooooCGCqAAqooo"],
  [3888,1473,"ooHBDAAqoooooGAAABqooo"],
  [3888,3417,"ooGBDAAqoooooGAAABqooo"],
  [23328,3957,"oIKqCqAAqoooAqoooooABA"],
  [23328,11733,"oMFqCqAAqoooAqoooooABA"],
  [23328,1617,"ooEEqoooCCqCqAAqooooAB"],
  [23328,13281,"ooDEqoooCCqCqAAqooooBB"],
  [23328,10689,"ooDGBqooEqCqAAqoooooBB"],
  [23328,18465,"ooDGBqooEqCqAAqoooooBB"],
  [23328,3381,"oCAKAqooooHBqAAqoAqooo"],
  [23328,19221,"oIADBAqooABqoooooooABA"],
  [7776,3219,"oooGCDAAqooDqAAqooooC"],
  [7776,7521,"oooCECABqooABqooooBB"],
  [23328,19509,"oIIAAAqoooAqoooooABA"],
  [23328,7107,"ooBBJBqooEqCqAAqoooo"],
  [23328,17169,"ooECIqCqAAqooooooAB"],
  [23328,7989,"oGHqCqAAqoooooooABA"],
  [3888,195,"ooABHqooDqCqAAqooo"],
  [23328,15873,"ooDCGCqAAqooooooBB"],
  [23328,4209,"ooECGCqAAqooooooAB"],
  [1296,1167,"ooooCqCqIqCqAAqoo"],
  [7776,3489,"oooCCDBAAqoooooBB"],
  [7776,1761,"oooCCFAAAqoooooBB"],
  [23328,18645,"oCMCqAAqooooCAqoo"],
  [23328,5505,"ooDIABAAqooooooBB"],
  [23328,18933,"oCKBqooCCqAAqoooo"],
  [23328,15765,"oGFAAAqoooooooABA"],
  [3888,3597,"oAIqooDqCqAAqooo"],
  [23328,8097,"ooDEqACAqoooooBB"],
  [23328,19761,"ooEEqACAqoooooAB"],
  [3888,2769,"ooDCACAqoooooAB"],
  [3888,1923,"ooABHqoCqAAqooo"],
  [7776,5793,"ooDCAABqoooooBB"],
  [23328,1689,"ooGBFqCqAAqoooo"],
  [23328,13353,"ooGBFqCqAAqoooo"],
  [23328,17241,"ooCABAqHAqoooo"],
  [23328,9465,"ooGBDAAAqoooo"],
  [23328,21129,"ooGBDAAAqoooo"],
  [3888,1491,"ooABHqAAqooo"],
  [23328,10869,"oCEFqAAqoooo"],
  [3888,2787,"ooADCABqooo"],
  [3888,627,"ooABFAAqooo"],
  [23328,13749,"oCEBABqoooo"],
  [23328,21525,"oCAECAqoooo"],
  [23328,17205,"oCGACAqoooo"],
  [23328,22389,"oCGAABqoooo"],
  [23328,12885,"oCACDAqoooo"],
  [3888,1005,"oAIqAAqooo"],
  [3888,1869,"oAAEAqooo"],
  [23328,12021,"oCEBAqooo"],
  [3888,141,"ooCqA"],
  [3888,2157,"ooCqA"],
  [3888,3021,"ooCqA"],
  [7776,7341,"ooDqA"],
  [7776,2589,"ooCqA"],
  [23328,2733,"ooDqA"],
  [23328,18285,"ooDqA"],
  [23328,16413,"ooCqA"],
  [23328,4749,"ooDqA"],
  [23328,5613,"ooDqA"],
  [23328,13389,"ooDqA"],
  [3888,1059,"ooIAEEAqooooooooooCACBBACBABqoooCBAqooBBqoooooooEqAACEAAqooo"],
  [7776,1041,"ooIBJABqoooooooooCAAqooCqAGqCqAAqoooCEAAqooooooFqCqAABqo"],
  [648,447,"ooEBIAqooooFqoCqAAqAqoooooEFCDAqoooooooAAFqCqAAqBqoo"],
  [1296,123,"oooCMACAqooooooooCCBCBAqooBBqAAqoooooooCCqCqAABqo"],
  [3888,3147,"oooGDFqooooooooEqAADAqooAABBACAqooooooCqCqAABqo"],
  [3888,843,"oooCEDGqoCqAAqoooDEAqoooooGqCqAAqooooIqCqAAqoo"],
  [1296,1167,"ooooGGBBAqooooooCCqAAqoooEqoCqAAqooGABAAqoo"],
  [3888,1851,"oooCGEAABqoooooCEAAqoooooooCCqCqAABqo"],
  [1296,303,"ooooGADDAAqooooooEqoCqAAqooGEqAAAqoo"],
  [1296,159,"ooKBqooCCqAAqoooooooGCABCABqooABqoo"],
  [3888,2139,"oooCEBBBBqooooDGqAAqoooooEBACAqooo"],
  [1296,267,"oooCEDAqoooooEqoCqAAqooGEqCqAAqoo"],
  [3888,3507,"ooIAGqooDqCqAAqoooooooCGABACAqooo"],
  [7776,5073,"oJBBqoooooHBqAAqoooooAAJCCqAAqooo"],
  [1296,15,"ooooGCADABqooooABBBqooooIqAAAqoo"],
  [7776,2823,"ooooCAGGqAAqooooCEAAqooooEBAAqoo"],
  [1296,987,"oooIADCAqoooooEqAAqoooCqAEAAqoo"],
  [3888,1347,"ooIAGqoCqAAqoooooooCCqAIAAAqooo"],
  [3888,2355,"ooADIEAqoooooFqooooCCAACAAAqooo"],
  [7776,5415,"ooooCAGGqAAqooooooCAEACqAAqooo"],
  [7776,7521,"oooCEAFAAqooooooooCGEqCqAAqooB"],
  [3888,2877,"oAKBAqooABqoooooGBqooEqAAAqoo"],
  [3888,2319,"ooooGADBBAAqooooooEFCCqAAqooo"],
  [7776,5217,"oooCIBBqooFqCqAAqooCAqoooooBB"],
  [7776,1005,"oGEqooDqCqAAqooooooCIqCqAAqoo"],
  [3888,717,"ooGAFAAqoooooooIABAABBqooooA"],
  [3888,1149,"ooGCCABqoooooooGFABAABqooooA"],
  [3888,3741,"ooEFACAqoooooooGDFABAAqooooA"],
  [3888,951,"oEEqoCqAAqooooooCqoGCCqAAqoo"],
  [3888,753,"ooDABIAqooooHBqAAqoAqoooooAB"],
  [3888,3615,"ooooEFAACBAqooooooGABAABqooo"],
  [3888,3201,"ooDCAIAqooooHBqAAqoAqoooooAB"],
  [7776,231,"ooooCAGGqAAqoCAqoooooEBAAqoo"],
  [7776,6081,"oooGBADABqoooooABABBqoooooBB"],
  [7776,4929,"oooCECABqoooooooCGEqCqAAqooB"],
  [3888,2643,"ooGBABBqoooooooCEBqAADAqooo"],
  [7776,2571,"oooHFEAqooooooAADAAAqDAqooo"],
  [1296,591,"ooooEDBACAqoooooGEqCqAAqoo"],
  [3888,51,"ooIAEAAqoooooooCEFABAAqooo"],
  [3888,2931,"ooGBCCAqoooooooCAGAAABqooo"],
  [3888,1203,"ooAPAAAqoooooooIBAAAAAqooo"],
  [3888,609,"oDFEAqooooooAADAAAqoooooAB"],
  [7776,3489,"oooIACBCAqoooooABCAqooooBB"],
  [7776,1383,"ooooCGABBqooooEqAAqBBBqooo"],
  [7776,5559,"oECCAqooooooooCAGABAABqooo"],
  [1296,879,"ooEBABqoooooooCqAAEBAAqoo"],
  [1296,735,"ooooEDBAABqoooooCqAADAqoo"],
  [3888,915,"oCHqAAqoooooooCGEqCqAAqoo"],
  [3888,1275,"oooCGEAAAqooooooGCCqAAqoo"],
  [7776,663,"oooABGFqAAqooooooCCqAAqo"],
  [7776,2625,"oooIACBABqoooCBAqoooooBB"],
  [7776,6369,"oooGBADAqoooEBAAqoooooBB"],
  [3888,1635,"ooAHFqAAqoooGqoCqAAqooo"],
  [7776,5361,"oJDAAqoooooooAAFqAABqoo"],
  [3888,3795,"ooADCEAqoooooEqCqAAqoo"],
  [7776,1959,"ooooCEDFqCqAAqooCAqooo"],
  [7776,5703,"ooooIAFCqAAqooGqAAqooo"],
  [7776,3597,"oGABAqooooooCEBACAqooo"],
  [7776,4065,"oooCEADBAqooABqoooooBB"],
  [7776,3975,"ooooCGABBqooECqAAqooo"],
  [7776,2247,"ooooCEDDAAqooDqAAqooo"],
  [7776,4893,"oEBqooooEqoooCCqCqAAq"],
  [3888,2211,"ooADEqooDqCqAAqooooB"],
  [3888,339,"oEADAqooooCACAqooooB"],
  [7776,2301,"oEBqooooEqACGqAAqooo"],
  [7776,2337,"oooCECABqooABqooooBB"],
  [7776,4353,"oooCCHqCqAAqoooooBB"],
  [7776,897,"oooCCFCqAAqoooooBB"],
  [3888,1779,"ooADEqoCqAAqooooB"],
  [7776,6567,"ooooCGABBqAAqooo"],
  [3888,3777,"ooDABCAqoooooAB"],
  [7776,4407,"oooABAHqAAqooo"],
  [3888,3075,"ooADCAAqooooB"],
  [7776,5847,"oooABCABBqooo"],
  [7776,2679,"oooABCCCAqooo"],
  [7776,3543,"oooABAFAAqooo"],
  [7776,1815,"oooABADBAqooo"],
  [3888,771,"ooADADAqooo"],
  [3888,3651,"ooADCCAqooo"],
  [7776,6675,"ooABDBAqooo"],
  [7776,6189,"oAEBAqooo"],
  [7776,7197,"ooCqA"],
  [7776,573,"ooCqA"],
  [7776,7773,"ooCqA"],
  [7776,69,"ooCA"],
  [7776,2661,"ooCA"],
  [7776,933,"ooCA"],
  [7776,6117,"ooCA"],
  [7776,3525,"ooCA"],
  [7776,4389,"ooCA"],
  [7776,1797,"ooCA"],
  [7776,6981,"ooCA"],
  [7776,4677,"ooCA"],
  [7776,2085,"ooCA"],
  [7776,7269,"ooCA"],
  [7776,5541,"ooCA"],
  [7776,2949,"ooCA"],
  [7776,6405,"ooCA"],
  [7776,4101,"ooCA"],
  [7776,1509,"ooCA"],
  [7776,4965,"ooCA"],
  [7776,2373,"ooCA"],
  [7776,7557,"ooCA"],
  [7776,645,"ooCA"],
  [7776,5829,"ooCA"],
  [7776,3237,"ooCA"],
  [23328,15153,"ooOBCBABqoooooooooooDECqAAqoooDCDAAqABqooooooDAACEAAqooo"],
  [23328,18609,"ooIBBDEAqoooooGqCqAAqBqoooooEECqAAqoooo"],
  [23328,7377,"ooKECqooCqCqAAqooooooHEqoCqCqAAqoo"],
  [23328,1077,"oCGCEAqoooooEqCqAAqoooooEqACAqoo"],
  [23328,17745,"ooKCFBqAAqooooooooDAAABDABqoooo"],
  [23328,3057,"ooKGqoCqCqAABqoooooECBAAqoooo"],
  [23328,16683,"ooHAGqCqAAqoooGBAqooABqoooooA"],
  [23328,5937,"ooKCBABqoooBBAqoooooEBBAAqooo"],
  [23328,21849,"ooICBACAqooooooEBACABqoooo"],
  [23328,14721,"oooCECADABqooooADAqoooooBB"],
  [23328,16629,"oIAHqoCqAAqoooABqooooooABA"],
  [23328,10833,"ooIDCBAAqoooooooHCCqAAqoo"],
  [23328,5001,"ooGDCBAAqoooooooHCCqAAqoo"],
  [23328,16665,"ooGDCBAAqoooooooHCCqAAqoo"],
  [23328,21705,"ooCABEqoooooAIFCCqAAqoooo"],
  [23328,22497,"oooCCHqoCqCqAABqooooooBB"],
  [23328,11481,"ooGDEAAAqoooooEEAAAqoooo"],
  [23328,23145,"ooGDEAAAqoooooEEAAAqoooo"],
  [23328,8907,"oooDAEqoooCCqCqAAqoooA"],
  [23328,20571,"oooCAEqoooCCqCqAAqoooA"],
  [23328,17601,"oooIAEAAAqoDAqooooooBB"],
  [23328,1131,"oooDAEqoooCCqCqAAqoooA"],
  [23328,12795,"oooCAEqoooCCqCqAAqoooA"],
  [23328,4137,"ooIEAAABqoooFqAAqoooo"],
  [23328,15801,"ooIEAAABqoooFqAAqoooo"],
  [23328,9969,"ooKEAAABqoooFqAAqoooo"],
  [23328,6945,"oooCIBBqCqAAqooooooBB"],
  [23328,3723,"oooDAEqACAqooooA"],
  [23328,15387,"oooCAEqACAqooooA"],
  [23328,19185,"ooIBFqCqAAqoooo"],
  [23328,2049,"ooDABABqoooooBB"],
  [23328,9825,"ooDABABqoooooBB"],
  [23328,13713,"ooEABABqoooooAB"],
  [23328,21489,"ooEABABqoooooAB"],
  [23328,3633,"ooIBDAAAqoooo"],
  [23328,12957,"ooCqA"],
  [23328,19005,"ooCqA"],
  [23328,5181,"ooCqA"],
  [23328,10941,"ooCqA"],
  [23328,22605,"ooDqA"],
  [23328,11229,"ooCqA"],
  [23328,15981,"ooDqA"],
  [23328,8205,"ooDqA"]
];
const paths=covers.flat().concat(extra);

// Work with two adjacent lifts throughout. They determine the affine
// coefficients by subtraction and fix every universal parity guard.
function check(test,msg) { if (!test) throw Error(msg); }
function gcd(a,b) {
  while (b) [a,b]=[b,a%b];
  return a;
}
const all=[], graph=Array.from({length:P/18},()=>[]);
let minimumOdd=null;
function path([m,r,word]) {
  check(P%m===0 && m%18===0 && r>0 && r<m && r%18===15,"domain");
  const M=BigInt(m), R=BigInt(r);
  let x=R, z=R+M;
  function site(u,v) {
    check(u*17n>=R && (v-u)*17n>=M,"low vertex");
    check(u<=44000n*R && v-u<=44000n*M,"high vertex");
  }
  function odd() {
    check(x%2n===1n && z%2n===1n && x>=13n,"odd source");
    if (minimumOdd===null || x<minimumOdd) minimumOdd=x;
  }
  function trim() {
    site(x,z);
    while (x%2n===0n && z%2n===0n) {
      x/=2n; z/=2n; site(x,z);
    }
  }
  const tests=[];
  for (const ch of word) {
    if (ch==="o") {
      odd();
      x=(3n*x+1n)/2n;
      z=(3n*z+1n)/2n;
    } else if (ch==="q") {
      const a=z-x, b=x;
      check(a%18n===0n && b%18n===15n,"test input");
      check(6n*a>=7n*M && 6n*b>=7n*R,"growth");
      check(a<=25000n*M && b<=25000n*R,"cap");
      for (const [A,B] of all)
        check((B-b)%gcd(A,a)!==0n,"collision");
      all.push([a,b]);
      tests.push([a,b,discount(a,b,M,R)]);
      ++x;
      ++z;
    } else {
      check(/^[A-Z]$/.test(ch),"inverse code");
      const j=BigInt(ch.charCodeAt(0)-64);
      const factor=2n**j;
      site(factor*x/2n,factor*z/2n);
      check(factor*x%3n===1n && factor*z%3n===1n,"inverse");
      x=(factor*x-1n)/3n;
      z=(factor*z-1n)/3n;
      odd();
    }
    trim();
  }
  const X=x, Z=z;
  x=R+1n; z=R+1n+M; trim();
  check(X===x && Z===z,"endpoint");

  for(let n=r;n<P;n+=m){
    const choices=[];
    for(const [a,b,c] of tests){
      const g=gcd(BigInt(P),a*BigInt(P/m));
      const t=(b+a*BigInt((n-r)/m))%g;
      check(t%18n===15n && g%18n===0n,"child row");
      choices.push([Number((t-15n)/18n),Number(g/18n),c]);
      // No direct link from the smaller control root to the larger one.
      if(n===267) check(b+a*BigInt((n-r)/m)!==339n,"linked roots");
    }
    graph[(n-15)/18].push(choices);
  }
}
function discount(a,b,M,R) {
  let low=0n, high=BigInt(S);
  const limit=BigInt(S)**D;
  while(high-low>1n){
    const t=(low+high)/2n, p=t**D;
    if(p*a<=limit*M && p*b<=limit*R) low=t;
    else high=t;
  }
  return Number(low);
}
function update(h) {
  return graph.map(words=>{
    let sum=0;
    for(const choices of words){
      let least=S*S;
      for(const [first,stride,c] of choices){
        for(let j=first;j<h.length;j+=stride) least=Math.min(least,h[j]*c);
      }
      sum+=least;
    }
    check(Number.isSafeInteger(sum),"weight sum");
    return Math.min(S,Number(BigInt(sum)/BigInt(S)));
  });
}
for (const p of paths) path(p);
console.log("paths, tests, minimum odd source",paths.length,all.length,String(minimumOdd));
let h=graph.map(()=>S), changes=0;
for(;;) {
  const next=update(h);
  if (next.every((v,j)=>v===h[j])) break;
  h=next; ++changes;
  check(changes<=500,"weight iteration");
}
check(h.every(x=>3*x>=S) && h[14]===S && h[18]===S,"insufficient minimum");
console.log("changes, min, max, sum",changes,Math.min(...h),Math.max(...h),h.reduce((a,b)=>a+b));
console.log("control root weights",h[(267-15)/18],h[(339-15)/18]);
