from sklearn.base import TransformerMixin, BaseEstimator
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
import numpy as np
import pandas as pd

class Feature_Engineering(BaseEstimator, TransformerMixin):
  def __init__(self):
    """
    Initialize the Feature_Engineering transformer.
    Attributes
    ----------
    cat_cols : list
        Predefined categorical columns for label encoding.
    cols_to_normalize : list
        Numeric columns to scale with MinMaxScaler.
    d_cols : list
        D columns to fill missing values with -1.
    m_cols : list
        M columns to convert to 0/1 integers.
    email_map : dict
        Mapping of email domains to groups.
    numeric_id_cols : list
        List of numeric ID columns.
    cat_col_2 : list
        Additional categorical columns for separate encoding.
    count_encoding_cols : list
        Columns for count encoding.
    label_encoders : dict
        LabelEncoders for main categorical columns.
    min_max_scaler : MinMaxScaler
        Scaler for numeric columns.
    freq_map : dict
        Frequency map for card1 column.
    agg_map : DataFrame
        Aggregated transaction amount stats per UID.
    count_map : dict
        Count encoding maps per column.
    cat_encoders : dict
        LabelEncoders for additional categorical columns.
    """
    self.cat_cols = ['ProductCD', 'card4', 'card6', 'P_emaildomain', 'R_emaildomain', 'M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'id_12', 'id_15', 'id_16', 'id_23', 'id_27', 'id_28', 'id_29', 'id_30', 'id_31', 'id_33', 'id_34', 'id_35', 'id_36', 'id_37', 'id_38', 'DeviceType', 'DeviceInfo', 'uid', 'uid2', 'P_emaildomain_group', 'DeviceInfo_clean']
    self.num_cols = ['TransactionDT', 'TransactionAmt', 'card1',
       'card2', 'card3', 'card5', 'addr1', 'addr2', 'dist1', 'dist2',
       'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'C11',
       'C12', 'C13', 'C14', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7',
       'D8', 'D9', 'D10', 'D11', 'D12', 'D13', 'D14', 'D15', 'V1', 'V2',
       'V3', 'V4', 'V5', 'V6', 'V7', 'V8', 'V9', 'V10', 'V11', 'V12',
       'V13', 'V14', 'V15', 'V16', 'V17', 'V18', 'V19', 'V20', 'V21',
       'V22', 'V23', 'V24', 'V25', 'V26', 'V27', 'V28', 'V29', 'V30',
       'V31', 'V32', 'V33', 'V34', 'V35', 'V36', 'V37', 'V38', 'V39',
       'V40', 'V41', 'V42', 'V43', 'V44', 'V45', 'V46', 'V47', 'V48',
       'V49', 'V50', 'V51', 'V52', 'V53', 'V54', 'V55', 'V56', 'V57',
       'V58', 'V59', 'V60', 'V61', 'V62', 'V63', 'V64', 'V65', 'V66',
       'V67', 'V68', 'V69', 'V70', 'V71', 'V72', 'V73', 'V74', 'V75',
       'V76', 'V77', 'V78', 'V79', 'V80', 'V81', 'V82', 'V83', 'V84',
       'V85', 'V86', 'V87', 'V88', 'V89', 'V90', 'V91', 'V92', 'V93',
       'V94', 'V95', 'V96', 'V97', 'V98', 'V99', 'V100', 'V101', 'V102',
       'V103', 'V104', 'V105', 'V106', 'V107', 'V108', 'V109', 'V110',
       'V111', 'V112', 'V113', 'V114', 'V115', 'V116', 'V117', 'V118',
       'V119', 'V120', 'V121', 'V122', 'V123', 'V124', 'V125', 'V126',
       'V127', 'V128', 'V129', 'V130', 'V131', 'V132', 'V133', 'V134',
       'V135', 'V136', 'V137', 'V138', 'V139', 'V140', 'V141', 'V142',
       'V143', 'V144', 'V145', 'V146', 'V147', 'V148', 'V149', 'V150',
       'V151', 'V152', 'V153', 'V154', 'V155', 'V156', 'V157', 'V158',
       'V159', 'V160', 'V161', 'V162', 'V163', 'V164', 'V165', 'V166',
       'V167', 'V168', 'V169', 'V170', 'V171', 'V172', 'V173', 'V174',
       'V175', 'V176', 'V177', 'V178', 'V179', 'V180', 'V181', 'V182',
       'V183', 'V184', 'V185', 'V186', 'V187', 'V188', 'V189', 'V190',
       'V191', 'V192', 'V193', 'V194', 'V195', 'V196', 'V197', 'V198',
       'V199', 'V200', 'V201', 'V202', 'V203', 'V204', 'V205', 'V206',
       'V207', 'V208', 'V209', 'V210', 'V211', 'V212', 'V213', 'V214',
       'V215', 'V216', 'V217', 'V218', 'V219', 'V220', 'V221', 'V222',
       'V223', 'V224', 'V225', 'V226', 'V227', 'V228', 'V229', 'V230',
       'V231', 'V232', 'V233', 'V234', 'V235', 'V236', 'V237', 'V238',
       'V239', 'V240', 'V241', 'V242', 'V243', 'V244', 'V245', 'V246',
       'V247', 'V248', 'V249', 'V250', 'V251', 'V252', 'V253', 'V254',
       'V255', 'V256', 'V257', 'V258', 'V259', 'V260', 'V261', 'V262',
       'V263', 'V264', 'V265', 'V266', 'V267', 'V268', 'V269', 'V270',
       'V271', 'V272', 'V273', 'V274', 'V275', 'V276', 'V277', 'V278',
       'V279', 'V280', 'V281', 'V282', 'V283', 'V284', 'V285', 'V286',
       'V287', 'V288', 'V289', 'V290', 'V291', 'V292', 'V293', 'V294',
       'V295', 'V296', 'V297', 'V298', 'V299', 'V300', 'V301', 'V302',
       'V303', 'V304', 'V305', 'V306', 'V307', 'V308', 'V309', 'V310',
       'V311', 'V312', 'V313', 'V314', 'V315', 'V316', 'V317', 'V318',
       'V319', 'V320', 'V321', 'V322', 'V323', 'V324', 'V325', 'V326',
       'V327', 'V328', 'V329', 'V330', 'V331', 'V332', 'V333', 'V334',
       'V335', 'V336', 'V337', 'V338', 'V339', 'id_01', 'id_02', 'id_03',
       'id_04', 'id_05', 'id_06', 'id_07', 'id_08', 'id_09', 'id_10',
       'id_11', 'id_13', 'id_14', 'id_17', 'id_18', 'id_19', 'id_20',
       'id_21', 'id_22', 'id_24', 'id_25', 'id_26', 'id_32']
    self.cols_to_normalize = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14']
    self.d_cols = [f'D{i}' for i in range(1, 16)]
    self.m_cols = [f'M{i}' for i in range(1, 10)]
    self.email_map = {
      'gmail.com':'google', 'yahoo.com':'yahoo', 'hotmail.com':'microsoft',
      'outlook.com':'microsoft', 'icloud.com':'apple'
    }
    self.numeric_id_cols = ['id_01', 'id_02', 'id_03', 'id_04', 'id_05', 'id_06', 'id_07',
       'id_08', 'id_09', 'id_10', 'id_11', 'id_13', 'id_14', 'id_17',
       'id_18', 'id_19', 'id_20', 'id_21', 'id_22', 'id_24', 'id_25',
       'id_26', 'id_32']

    # alredy handled in cat_cols
    # self.cat_col_2 = ['DeviceInfo', 'P_emaildomain_group', 'DeviceInfo_clean']
    # self.cat_encoders = {col: LabelEncoder() for col in self.cat_col_2}


    self.count_encoding_cols = ['card1', 'addr1', 'P_emaildomain']

    self.label_encoders = {col : LabelEncoder() for col in self.cat_cols}
    self.min_max_scaler = MinMaxScaler()
    self.freq_map = None
    self.agg_map = None
    self.count_map = {}

  @staticmethod
  def safe_label_encode(le, series):
    """Transform series with LabelEncoder and handle unseen labels."""
    series = series.astype(str)
    series = series.where(series.isin(le.classes_), 'unknown')  # replace unseen with 'unknown'
    if 'unknown' not in le.classes_:
        le.classes_ = np.append(le.classes_, 'unknown')
    return le.transform(series)

  @staticmethod
  def reduce_mem_usage(df):
    """
    Reduce memory usage of a DataFrame by downcasting numeric columns.

    Parameters
    ----------
    df : pd.DataFrame
        Input DataFrame to optimize.

    Returns
    -------
    df : pd.DataFrame
        DataFrame with reduced memory usage. Numeric types downcast to smallest possible type.
    """
    for col in df.columns:
        col_type = df[col].dtype
        if col_type != object:
            c_min, c_max = df[col].min(), df[col].max()
            if str(col_type)[:3] == 'int':
                if c_min > np.iinfo(np.int8).min and c_max < np.iinfo(np.int8).max:
                    df[col] = df[col].astype(np.int8)
                elif c_min > np.iinfo(np.int16).min and c_max < np.iinfo(np.int16).max:
                    df[col] = df[col].astype(np.int16)
                elif c_min > np.iinfo(np.int32).min and c_max < np.iinfo(np.int32).max:
                    df[col] = df[col].astype(np.int32)
            else:
                df[col] = df[col].astype(np.float32)
    return df

  def _create_derived_features(self, df):
    # UID
    df['uid'] = df['card1'].astype(str) + '_' + df['addr1'].astype(str)
    df['uid2'] = df['uid'] + '_' + df['P_emaildomain'].astype(str)

    # Email domain grouping
    df['P_emaildomain_group'] = df['P_emaildomain'].map(self.email_map).fillna('other')

    # Device info
    df['DeviceInfo'] = df['DeviceInfo'].fillna('unknown').astype(str)
    df['DeviceInfo_clean'] = df['DeviceInfo'].str.lower().str.extract(r'([a-z]+)')
    df['DeviceInfo_clean'] = df['DeviceInfo_clean'].fillna('unknown')

    #fill missing values of categorical columns with 'unknown'
    for col in self.cat_cols:
      df[col] = df[col].fillna('unknown')

    for col in self.num_cols:
      df[col] = df[col].fillna(-1)

    return df


  @staticmethod
  def safelog(x, eps=1e-9):
    """
    Compute a safe logarithm of x.

    Parameters:
        x : array-like or scalar
            Input values. Can include zeros or very small numbers.
        eps : float, optional
            Small value added to avoid log(0). Default 1e-9.

    Returns:
        array-like or scalar
            Log-transformed values.
    """
    if isinstance(x, pd.Series):
        x = x.to_numpy(dtype=np.float32, copy=False)
    else:
        x = np.array(x, dtype=np.float32, copy=False)

    # Replace negative or NaN values with 0
    x = np.where(np.isnan(x) | (x < 0), 0, x)
    return np.log(x + eps)



  def fit(self, X, y=None):
    """
    Fit the transformer on training data.

    This method learns:
    - Aggregation statistics (mean, std, min, max) of TransactionAmt per UID.
    - LabelEncoder mappings for predefined categorical columns.
    - Frequency map for 'card1'.
    - Count maps for specified columns.
    - MinMaxScaler parameters for numeric columns.
    - LabelEncoder mappings for additional categorical columns.

    Parameters
    ----------
    X : pd.DataFrame
        Training DataFrame.
    y : pd.Series or None, optional
        Target values (not used, included for scikit-learn compatibility).

    Returns
    -------
    self : Feature_Engineering
        Fitted transformer.
    """

    X = self._create_derived_features(X)
    #save aggregation of transaction amount
    agg = X.groupby('uid')['TransactionAmt'].agg(['mean','std','min','max'])
    agg.columns = ['uid_amt_mean','uid_amt_std','uid_amt_min','uid_amt_max']
    self.agg_map = agg

    for col,le in self.label_encoders.items():
      le.fit(X[col].astype(str))

    self.freq_map = X['card1'].value_counts().to_dict()

    self.min_max_scaler.fit(X[self.cols_to_normalize])

    for col in self.count_encoding_cols:
      self.count_map[col] = X.groupby(col)[col].count().to_dict()

    # alredy handled
    # for col,le in self.cat_encoders.items():
    #   le.fit(X[col].astype(str))

    return self

  def transform(self, df):
    """
    Apply feature engineering transformations to the DataFrame.

    Transformations include:
    - Creating UID features.
    - Deriving time features from TransactionDT.
    - Calculating differences and log transforms of TransactionAmt.
    - Merging aggregation statistics per UID.
    - Label encoding of categorical features.
    - Frequency and count encoding.
    - Log transform of distance features.
    - MinMax scaling of numeric columns.
    - Filling missing values for D, M, and ID columns.
    - Device and email domain processing.
    - Memory optimization.

    Parameters
    ----------
    X : pd.DataFrame
        Input DataFrame to transform.

    Returns
    -------
    df : pd.DataFrame
        Transformed DataFrame with new features.

    y : pd.DataFrame
        Target if available, else None.
    """
    df = df.drop(columns=['TransactionID'], errors='ignore')
    y = df['isFraud'] if 'isFraud' in df.columns else None
    if y is not None:
        df = df.drop(columns=['isFraud'])

    df = self._create_derived_features(df)

    # since given transactionDT is delta time, i.e it is time offset from start of data collection in seconds, let us derive some useful date and time data from it
    new_cols = {}
    DT = df['TransactionDT'] / (24 * 60 * 60)
    new_cols['DT'] = DT
    new_cols['DT_day'] = np.floor(DT)
    new_cols['DT_hour'] = np.floor(DT * 24 % 24)
    new_cols['DT_weekday'] = np.floor(DT % 7)
    new_cols['DT_month'] = np.floor(DT / 30)

    new_cols['amt_diff'] = df.groupby('uid')['TransactionAmt'].diff().fillna(0)

    new_cols['TransactionAmt_log'] = pd.Series(self.safelog(df['TransactionAmt']), index=df.index)
    # df['DT'] = df['TransactionDT'] / (24 * 60 * 60)
    # df['DT_day'] = np.floor(df['DT'])           # day number
    # df['DT_hour'] = np.floor(df['DT'] * 24 % 24)
    # df['DT_weekday'] = np.floor(df['DT'] % 7)
    # df['DT_month'] = np.floor(df['DT'] / 30)

    #let us see the transaction amount difference done by transaction of same user
    # df['amt_diff'] = df.groupby('uid')['TransactionAmt'].diff()
    # df['amt_diff'] = df['amt_diff'].fillna(0)

    #log transform of transaction amount to remove skewness
    # df['TransactionAmt_log'] = self.safelog(df['TransactionAmt'])

    df = df.merge(self.agg_map, on='uid', how='left')
    #ratio of transaction amount to mean transaction amount
    # df['amt_to_mean'] = df['TransactionAmt'] / df['uid_amt_mean']
    new_cols['amt_to_mean'] = df['TransactionAmt'] / df['uid_amt_mean'].replace({0: np.nan})
    new_cols['amt_to_mean'] = new_cols['amt_to_mean'].fillna(0)

    if new_cols:
      new_df = pd.DataFrame(new_cols, index=df.index)
      df = pd.concat([df, new_df], axis=1)

    #Label encoding fro categorical features
    for col,le in self.label_encoders.items():
      df[col] = self.safe_label_encode(le, df[col])
      # df[col] = le.transform(df[col].astype(str))

    #memory optimization
    df[self.cat_cols] = df[self.cat_cols].astype('int16')

    #frequency encoding of card1 as many unique values are present here
    df['card1_freq'] = df['card1'].map(self.freq_map)
    df['dist1_log'] = self.safelog(df['dist1'])

    df[self.cols_to_normalize] = self.min_max_scaler.transform(df[self.cols_to_normalize])

    df[self.d_cols] = df[self.d_cols].fillna(-1)
    df[self.m_cols] = df[self.m_cols].fillna(False)  # or fillna(0)
    df[self.m_cols] = df[self.m_cols].astype(int)

    # Numeric IDs → fill NaN with -1
    df[self.numeric_id_cols] = df[self.numeric_id_cols].fillna(-1)

    for col in self.count_encoding_cols:
      df[col + '_count'] = df[col].map(self.count_map[col])

    df = self.reduce_mem_usage(df)

    for col in df.select_dtypes(include=np.number).columns:
      df[col] = df[col].fillna(-1)

    # already handled
    # for col,le in self.cat_encoders.items():
    #   df[col] = self.safe_label_encode(le, df[col])
      # df[col] = le.transform(df[col].astype(str))

    return df, y
